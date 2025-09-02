from . import prices_bp
from flask import request, jsonify
from sqlalchemy import func
from datetime import datetime, timedelta
from models import db, PriceReport, Commodity, Region

@prices_bp.route('/', methods=['GET'])
def list_prices():
    commodity = request.args.get('commodity')
    region = request.args.get('region')
    agg = request.args.get('agg')  # avg|min|max
    days = int(request.args.get('days', 7))

    q = db.session.query(PriceReport, Commodity.name.label('commodity'), Region.name.label('region')) \
        .join(Commodity, PriceReport.commodity_id == Commodity.id) \
        .join(Region, PriceReport.region_id == Region.id)

    if commodity:
        q = q.filter(func.lower(Commodity.name) == commodity.lower())
    if region:
        q = q.filter(func.lower(Region.name) == region.lower())

    if agg in ('avg', 'min', 'max'):
        since = datetime.utcnow() - timedelta(days=days)
        q = q.filter(PriceReport.reported_at >= since)
        agg_col = {
            'avg': func.avg(PriceReport.price),
            'min': func.min(PriceReport.price),
            'max': func.max(PriceReport.price),
        }[agg]
        row = db.session.query(
            agg_col.label('value'),
            func.count(PriceReport.id).label('count')
        ).select_from(PriceReport) \
         .join(Commodity, PriceReport.commodity_id == Commodity.id) \
         .join(Region, PriceReport.region_id == Region.id)
        if commodity:
            row = row.filter(func.lower(Commodity.name) == commodity.lower())
        if region:
            row = row.filter(func.lower(Region.name) == region.lower())
        row = row.filter(PriceReport.reported_at >= since).one()
        return jsonify({
            'commodity': commodity,
            'region': region,
            'aggregation': agg,
            'days': days,
            'value': float(row.value) if row.value is not None else None,
            'count': row.count
        }), 200

    q = q.order_by(PriceReport.reported_at.desc()).limit(100)
    data = []
    for pr, c_name, r_name in q.all():
        data.append({
            'id': pr.id,
            'commodity': c_name,
            'region': r_name,
            'price': pr.price,
            'unit': pr.unit,
            'market_name': pr.market_name,
            'reported_at': pr.reported_at.isoformat()
        })
    return jsonify(data), 200

@prices_bp.route('/', methods=['POST'])
def create_price():
    payload = request.get_json(force=True)
    commodity_name = payload.get('commodity')
    region_name = payload.get('region')
    price = payload.get('price')
    unit = payload.get('unit', 'kg')
    market_name = payload.get('market_name')
    user_id = payload.get('user_id')

    if not all([commodity_name, region_name, price]):
        return jsonify({'error': 'commodity, region, price are required'}), 400

    commodity = Commodity.query.filter(func.lower(Commodity.name) == commodity_name.lower()).first()
    if not commodity:
        commodity = Commodity(name=commodity_name)
        db.session.add(commodity)

    region = Region.query.filter(func.lower(Region.name) == region_name.lower()).first()
    if not region:
        region = Region(name=region_name)
        db.session.add(region)
        db.session.flush()

    pr = PriceReport(
        user_id=user_id,
        commodity=commodity,
        region=region,
        price=float(price),
        unit=unit,
        market_name=market_name
    )
    db.session.add(pr)
    db.session.commit()

    return jsonify({
        'id': pr.id,
        'commodity': commodity.name,
        'region': region.name,
        'price': pr.price,
        'unit': pr.unit,
        'market_name': pr.market_name,
        'reported_at': pr.reported_at.isoformat()
    }), 201

