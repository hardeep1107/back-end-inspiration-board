from flask import Blueprint, abort, make_response, request
from app import db
from app.models.board import Board

bp = Blueprint("boards_bp", __name__, url_prefix="/boards")


def validate_board(board_id):
    try:
        board_id = int(board_id)
    except ValueError:
        abort(make_response({"message": f"board {board_id} invalid"}, 400))

    board = db.session.get(Board, board_id)

    if not board:
        abort(make_response({"message": f"board {board_id} not found"}, 404))

    return board


@bp.post("")
def create_board():
    request_body = request.get_json()

    title = request_body.get("title")
    owner = request_body.get("owner")

    if not title or not title.strip():
        abort(make_response({"details": "Request body must include title."}, 400))

    if not owner or not owner.strip():
        abort(make_response({"details": "Request body must include owner."}, 400))

    new_board = Board(title=title.strip(), owner=owner.strip())

    db.session.add(new_board)
    db.session.commit()

    return make_response(new_board.to_dict(), 201)


@bp.get("")
def get_all_boards():
    query = db.select(Board).order_by(Board.board_id)
    boards = db.session.scalars(query)

    return [board.to_dict() for board in boards]


@bp.get("/<board_id>")
def get_one_board(board_id):
    board = validate_board(board_id)

    return board.to_dict()