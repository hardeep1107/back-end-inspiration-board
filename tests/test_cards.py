from app.models import Board, Card
from app import db

def test_get_board_cards(client, app):
    with app.app_context():
        board = Board(
            title="Test Board",
            owner="Hardeep"
        )

        db.session.add(board)
        db.session.commit()

        board_id = board.board_id

        card = Card(
            message="Testing my first card",
            board_id=board_id
        )

        db.session.add(card)
        db.session.commit()

    response = client.get(f"/boards/{board_id}/cards")

    assert response.status_code == 200

    data = response.get_json()

    assert len(data) == 1
    assert data[0]["message"] == "Testing my first card"
    assert data[0]["likes_count"] == 0


def test_get_cards_for_missing_board(client):
    response = client.get("/boards/999/cards")

    assert response.status_code == 404
    assert response.get_json() == {"error": "Board not found"}


def test_create_card(client, app):
    with app.app_context():
        board = Board(
            title="Test Board",
            owner="Hardeep"
        )
        db.session.add(board)
        db.session.commit()
        board_id = board.board_id

    response = client.post(
        f"/boards/{board_id}/cards",
        json={"message": "My new test card"}
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["message"] == "My new test card"
    assert data["likes_count"] == 0
    assert data["board_id"] == board_id


def test_create_card_for_missing_board(client):
    response = client.post(
        "/boards/999/cards",
        json={"message": "Test card"}
    )

    assert response.status_code == 404
    assert response.get_json() == {"error": "Board not found"}


def test_create_card_without_message(client, app):
    with app.app_context():
        board = Board(title="Test Board", owner="Hardeep")
        db.session.add(board)
        db.session.commit()
        board_id = board.board_id

    response = client.post(
        f"/boards/{board_id}/cards",
        json={}
    )

    assert response.status_code == 400
    assert response.get_json() == {
        "error": "Message is required"
    }


def test_create_card_with_long_message(client, app):
    with app.app_context():
        board = Board(title="Test Board", owner="Hardeep")
        db.session.add(board)
        db.session.commit()
        board_id = board.board_id

    response = client.post(
        f"/boards/{board_id}/cards",
        json={"message": "A" * 41}
    )

    assert response.status_code == 400
    assert response.get_json() == {
        "error": "Message cannot exceed 40 characters"
    }
    

def test_delete_card(client, app):
    with app.app_context():
        board = Board(
            title="Test Board",
            owner="Hardeep"
        )
        db.session.add(board)
        db.session.commit()

        board_id = board.board_id

        card = Card(
            message="Card to delete",
            board_id=board_id
        )
        db.session.add(card)
        db.session.commit()

        card_id = card.card_id

    response = client.delete(f"/cards/{card_id}")

    assert response.status_code == 200
    assert response.get_json() == {
        "message": "Card deleted successfully"
    }

    # Verify the card was deleted
    get_response = client.get(
        f"/boards/{board_id}/cards"
    )

    assert get_response.status_code == 200
    assert get_response.get_json() == []


def test_delete_missing_card(client):
    response = client.delete("/cards/999")

    assert response.status_code == 404
    assert response.get_json() == {"error": "Card not found"}


def test_like_card(client, app):
    with app.app_context():
        board = Board(
            title="Test Board",
            owner="Hardeep"
        )
        db.session.add(board)
        db.session.commit()

        board_id = board.board_id

        card = Card(
            message="Card to like",
            board_id=board_id
        )
        db.session.add(card)
        db.session.commit()

        card_id = card.card_id

    response = client.patch(f"/cards/{card_id}/like")

    assert response.status_code == 200

    data = response.get_json()

    assert data["card_id"] == card_id
    assert data["likes_count"] == 1
    assert data["message"] == "Card to like"
    assert data["board_id"] == board_id


def test_like_missing_card(client):
    response = client.patch("/cards/999/like")

    assert response.status_code == 404
    assert response.get_json() == {"error": "Card not found"}