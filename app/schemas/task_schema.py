from marshmallow import Schema, fields, validate, validates, ValidationError


VALID_STATUSES = ["Todo", "InProgress", "Done"]


class CreateTaskSchema(Schema):
    title = fields.String(
        required=True,
        validate=validate.Length(min=1, max=100)
    )

    description = fields.String(
        load_default="",
        validate=validate.Length(max=1000)
    )

    @validates("title")
    def validate_title(self, value, **kwargs):
        if not value.strip():
            raise ValidationError("Der Titel darf nicht leer sein.")


class UpdateTaskSchema(CreateTaskSchema):
    status = fields.String(
        required=True,
        validate=validate.OneOf(VALID_STATUSES)
    )


class UpdateTaskStatusSchema(Schema):
    status = fields.String(
        required=True,
        validate=validate.OneOf(VALID_STATUSES)
    )