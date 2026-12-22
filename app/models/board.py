from app import db


class Board(db.Model):
    __tablename__ = "board"

    board_id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    owner = db.Column(db.String(100), nullable=False)
    image_key = db.Column(db.String(500), nullable=True)
    
    cards = db.relationship("Card", back_populates="board")


    def to_dict(self):
        return {
            "board_id": self.board_id,
            "title": self.title,
            "owner": self.owner,
            "image_key": self.image_key,
        }