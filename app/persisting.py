from models import User, Comment

from main import session



user1= User(
    username="jona",
    email_address="jsjs@gmail.com",
    comments=[
        Comment(text="hello world"),
        Comment(text="please subscribe")
    ]
)

paul=User(
    username="paul",
    email_address="jjdijs@gmail.com",
    comments=[
        Comment(text="my name is paul"),
        Comment(text="whats up")
    ]
)

cathy=User(
    username="cathy",
    email_address="cathy@gmail.com",
)


session.add_all([user1,paul,cathy])
session.commit()