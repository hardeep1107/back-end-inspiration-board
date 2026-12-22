from flask import Blueprint, abort, make_response, request
from app import db
from app.models.board import Board
import os
import uuid
import boto3

from botocore.exceptions import ClientError
from flask import current_app

bp = Blueprint("boards_bp", __name__, url_prefix="/boards")

def get_s3_client():
    return boto3.client(
        "s3",
        region_name=os.getenv("AWS_REGION")
    )

def validate_board(board_id):
    # try:
    #     board_id = int(board_id)
    # except ValueError:
    #     abort(make_response({"message": f"board {board_id} invalid"}, 400))

    board = db.session.get(Board, board_id)

    if not board:
        abort(make_response({"message": f"board {board_id} not found"}, 404))

    return board


@bp.post("")
def create_board():
    request_body = request.get_json(silent=True)

    if not isinstance(request_body, dict):
        abort(make_response({"message": "Request body must be valid JSON."}, 400))

    title = request_body.get("title")
    owner = request_body.get("owner")

    if not title or not title.strip():
        abort(make_response({"message": "Title is required."}, 400))

    if not owner or not owner.strip():
        abort(make_response({"message": "Owner is required."}, 400))

    new_board = Board(title=title.strip(), owner=owner.strip())

    db.session.add(new_board)
    db.session.commit()

    return make_response(new_board.to_dict(), 201)


@bp.get("")
def get_all_boards():
    query = db.select(Board).order_by(Board.board_id)
    boards = db.session.scalars(query)

    return [board.to_dict() for board in boards]


@bp.get("/<int:board_id>")
def get_one_board(board_id):
    board = validate_board(board_id)
    return board.to_dict()


# @bp.post("/<int:board_id>/image/upload-url")
# def generate_image_upload_url(board_id):
#     board = validate_board(board_id)

#     request_body = request.get_json(silent=True)

#     if not isinstance(request_body, dict):
#         abort(make_response(
#             {"message": "Request body must be valid JSON."}, 400
#         ))

#     content_type = request_body.get("content_type")

#     allowed_types = [
#         "image/jpeg",
#         "image/png",
#         "image/webp"
#     ]

#     if content_type not in allowed_types:
#         abort(make_response(
#             {"message": "Unsupported image type."}, 400
#         ))

#     image_key = (
#         f"boards/{board.board_id}/cover/{uuid.uuid4()}"
#     )

#     s3 = get_s3_client()

#     try:
#         upload_url = s3.generate_presigned_url(
#             "put_object",
#             Params={
#                 "Bucket": os.getenv("S3_BUCKET_NAME"),
#                 "Key": image_key,
#                 "ContentType": content_type
#             },
#             ExpiresIn=300
#         )

#     except ClientError:
#         abort(make_response(
#             {"message": "Could not generate upload URL."}, 500
#         ))

#     return make_response({
#         "upload_url": upload_url,
#         "image_key": image_key
#     }, 200)


# @bp.post("/<int:board_id>/image/confirm")
# def confirm_board_image_upload(board_id):
#     board = validate_board(board_id)

#     request_body = request.get_json(silent=True)

#     if not isinstance(request_body, dict):
#         abort(make_response(
#             {"message": "Request body must be valid JSON."}, 400
#         ))

#     image_key = request_body.get("image_key")

#     expected_prefix = f"boards/{board.board_id}/cover/"

#     if (
#         not isinstance(image_key, str)
#         or not image_key.startswith(expected_prefix)
#     ):
#         abort(make_response(
#             {"message": "Invalid image key."}, 400
#         ))

#     s3 = get_s3_client()

#     try:
#         s3.head_object(
#             Bucket=os.getenv("S3_BUCKET_NAME"),
#             Key=image_key
#         )

#     except ClientError as error:
#         status_code = error.response.get(
#             "ResponseMetadata", {}
#         ).get("HTTPStatusCode")

#         if status_code == 404:
#             abort(make_response(
#                 {"message": "Uploaded image not found."}, 404
#             ))

#         abort(make_response(
#             {"message": "Could not verify uploaded image."}, 500
#         ))

#     board.image_key = image_key

#     db.session.commit()

#     return make_response(board.to_dict(), 200)