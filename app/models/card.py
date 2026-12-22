from app import db


class Card(db.Model):
    __tablename__ = "card"

    card_id = db.Column(db.Integer, primary_key=True)
    message = db.Column(db.String(40), nullable=False)
    likes_count = db.Column(db.Integer, nullable=False, default=0)

    # Foreign key connects Card to Board
    board_id = db.Column(
        db.Integer,
        db.ForeignKey("board.board_id"),
        nullable=False
    )

    def to_dict(self):
        return {
            "card_id": self.card_id,
            "message": self.message,
            "likes_count": self.likes_count,
            "board_id": self.board_id
        }

    # Each card belongs to one board
    board = db.relationship("Board", back_populates="cards")
