from database import Base as Base
from sqlalchemy import Column, Integer, String,Boolean,Text,ForeignKey #import necessary SQLAlchemy components  
from sqlalchemy_utils.types import ChoiceType#restrict column values to a set of choices
from sqlalchemy.orm import relationship #used to define relationships between models



#table for users
class User(Base):
    __tablename__ = 'users'
    id=Column(Integer,primary_key=True)
    username=Column(String(50),unique=True,index=True)
    email=Column(String(100),unique=True,index=True)
    password=Column(Text,nullable=True)
    is_staff=Column(Boolean,default=False)
    is_active=Column(Boolean,default=True)
    orders=relationship('Order',back_populates='user',lazy=True)

def __repr__(self):
        return f"<User {self.username}>"

class Order(Base):
#order status
        ORDER_STATUSES =(
            ('PENDING','pending'),
            ('SHIPPED','shipped'),
            ('DELIVERED','delivered'),
        )
#pizza choice
        PIZZA_SIZES=(
            ('PENDING','pending'),
            ('SHIPPED','shipped'),
            ('DELIVERED','delivered'),
        )
#pizza choice
        PIZZA_SIZES=(
            ('SMALL','small'),
            ('MEDIUM','medium'),
            ('LARGE','large'),
            ('EXTRA_LARGE','extra_large')
        )
#order model        
        __tablename__ = 'orders'
        id=Column(Integer,primary_key=True)
        quantity=Column(Integer,nullable=False)
        order_status=Column(ChoiceType(choices= ORDER_STATUSES),default="PENDING")
        pizza_size=Column(ChoiceType(choices=PIZZA_SIZES),default="SMALL")
        user_id=Column(Integer,ForeignKey('users.id'),nullable=False)
        user=relationship('User',back_populates='orders',lazy=True)

#
        def __repr__(self):
            return f"<Order {self.id}>"


        
     