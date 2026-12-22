from flask import Blueprint, request
from app import db
from app.models import Board, Card

cards_bp = Blueprint("cards", __name__)

@cards_bp.get("/boards/<int:board_id>/cards")
def get_board_cards(board_id):

    # Check if the board exists
    board_query = db.select(Board).where(Board.board_id == board_id)
    board = db.session.scalar(board_query)

    if board is None:
        return {"error": "Board not found"}, 404

    # Get all cards belonging to this board
    cards_query = db.select(Card).where(Card.board_id == board_id)
    cards = db.session.scalars(cards_query).all()

    # Convert cards into dictionaries
    response = [card.to_dict() for card in cards]

    return response, 200

@cards_bp.post("/boards/<int:board_id>/cards")
def create_card(board_id):

    # Check if the board exists
    board_query = db.select(Board).where(Board.board_id == board_id)
    board = db.session.scalar(board_query)

    if board is None:
        return {"error": "Board not found"}, 404

    # Get the request data
    request_body = request.get_json(silent=True) or {}

    message = request_body.get("message")

    # Validate the message
    if not isinstance(message, str) or not message.strip():
        return {"error": "Message is required"}, 400

    if len(message.strip()) > 40:
        return {"error": "Message cannot exceed 40 characters"}, 400

    # Create a new card
    new_card = Card(
        message=message.strip(),
        board_id=board_id
    )

    # Save the card to the database
    db.session.add(new_card)
    db.session.commit()

    return new_card.to_dict(), 201

@cards_bp.delete("/cards/<int:card_id>")
def delete_card(card_id):

    # Find the card
    card_query = db.select(Card).where(Card.card_id == card_id)
    card = db.session.scalar(card_query)

    # Check if the card exists
    if card is None:
        return {"error": "Card not found"}, 404

    # Delete the card
    db.session.delete(card)
    db.session.commit()

    return {"message": "Card deleted successfully"}, 200

@cards_bp.patch("/cards/<int:card_id>/like")
def like_card(card_id):

    # Find the card
    card_query = db.select(Card).where(Card.card_id == card_id)
    card = db.session.scalar(card_query)

    # Check if the card exists
    if card is None:
        return {"error": "Card not found"}, 404

    # Increase the likes count by 1
    card.likes_count += 1

    # Save the change
    db.session.commit()

    return card.to_dict(), 200
