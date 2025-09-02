from flask_sqlalchemy import SQLAlchemy

# Create the database instance
db = SQLAlchemy()

# Import all models here to ensure they are registered with the database
from .user import User
from .marketplace import Product
from .reminder import Reminder
from .region import Region
from .commodity import Commodity
from .price_report import PriceReport
from .tip import Tip

__all__ = ['db', 'User', 'Product', 'Reminder', 'Region', 'Commodity', 'PriceReport', 'Tip']
