from . import tips_bp
from flask import request, jsonify
from sqlalchemy import func
from models import db, Tip, Region

@tips_bp.route('/', methods=['GET'])
def list_tips():
    crop = request.args.get('crop')
    region = request.args.get('region')

    q = Tip.query
    if crop:
        q = q.filter(func.lower(Tip.crop) == crop.lower())
    if region:
        q = q.join(Region).filter(func.lower(Region.name) == region.lower())

    tips = q.order_by(Tip.created_at.desc()).limit(100).all()
    return jsonify([{
        'id': t.id,
        'title': t.title,
        'content': t.content,
        'crop': t.crop,
        'region': t.region.name if t.region else None,
        'created_at': t.created_at.isoformat()
    } for t in tips]), 200

@tips_bp.route('/', methods=['POST'])
def create_tip():
    payload = request.get_json(force=True)
    title = payload.get('title')
    content = payload.get('content')
    crop = payload.get('crop')
    region_name = payload.get('region')

    if not all([title, content]):
        return jsonify({'error': 'title and content are required'}), 400

    region_obj = None
    if region_name:
        region_obj = Region.query.filter(func.lower(Region.name) == region_name.lower()).first()
        if not region_obj:
            region_obj = Region(name=region_name)
            db.session.add(region_obj)
            db.session.flush()

    tip = Tip(title=title, content=content, crop=crop, region=region_obj)
    db.session.add(tip)
    db.session.commit()

    return jsonify({
        'id': tip.id,
        'title': tip.title,
        'content': tip.content,
        'crop': tip.crop,
        'region': tip.region.name if tip.region else None,
        'created_at': tip.created_at.isoformat()
    }), 201

