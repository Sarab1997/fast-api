from main import session
from models import User, Comment

comment=session.query(Comment).filter_by(id=17).first()

comment.text="This is an updated comment"

session.commit()