from app import db


class Board(db.Model):
    __tablename__ = "board"

    board_id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    owner = db.Column(db.String(100), nullable=False)

    # One board can have many cards
    cards = db.relationship("Card", back_populates="board")

    def to_dict(self):
        return {
            "board_id": self.board_id,
            "title": self.title,
            "owner": self.owner
        }