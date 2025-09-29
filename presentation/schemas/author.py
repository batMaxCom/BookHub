from marshmallow import Schema, validate, fields


class CreateAuthorSchema(Schema):
    first_name = fields.Str(
        required=True,
        validate=validate.Length(min=2, max=50)
    )
    last_name = fields.Str(
        required=True,
        validate=validate.Length(min=2, max=50)
    )
    biography = fields.Str(
        required=False,
        validate=validate.Length(min=2, max=500)
    )
    author_photo_url = fields.Str(
        validate=validate.Length(min=2, max=500),
        required=False
    )
    date_of_birth = fields.DateTime(
        required=False,
    )
    country = fields.Str(
        required=False,
        validate=validate.Length(min=2, max=50)
    )