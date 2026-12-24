from mongoengine import (
    Document,
    ReferenceField,
    StringField,
    IntField,
    FloatField,
    DateTimeField,
    CASCADE,
)
from datetime import datetime, timezone
from Models.user import Users
from Models.course import Course
from Models.subject import Subject

BLOOM_LAYERS_ORDER = ("remembering", "understanding", "apply", "hots")


class UserBloomLevel(Document):
    """Stores the current Bloom's taxonomy level per (user, scope, subject/course)."""

    user = ReferenceField(Users, required=True, reverse_delete_rule=CASCADE)
    course = ReferenceField(Course, required=True, reverse_delete_rule=CASCADE)
    subject = ReferenceField(Subject, required=False, default=None, reverse_delete_rule=CASCADE)
    scope = StringField(choices=["course", "subject"], required=True)
    current_layer = StringField(choices=list(BLOOM_LAYERS_ORDER), required=True)
    version = IntField(default=1)
    updated_at = DateTimeField(default=lambda: datetime.now(timezone.utc))

    meta = {
        "indexes": [
            {"fields": ["user", "scope", "subject"], "sparse": True},
            {"fields": ["user", "scope", "course"]},
        ]
    }


class UserBloomLevelLog(Document):
    """Append-only audit log of Bloom's level transitions for a student."""

    user = ReferenceField(Users, required=True, reverse_delete_rule=CASCADE)
    course = ReferenceField(Course, required=True, reverse_delete_rule=CASCADE)
    subject = ReferenceField(Subject, required=False, default=None, reverse_delete_rule=CASCADE)
    scope = StringField(choices=["course", "subject"], required=True)
    from_layer = StringField(choices=list(BLOOM_LAYERS_ORDER), default=None)
    to_layer = StringField(choices=list(BLOOM_LAYERS_ORDER), required=True)
    reason = StringField(
        choices=["calibration", "promote", "demote", "clamp"],
        required=True,
    )
    score = FloatField(default=0.0)
    page_id = StringField(required=True)
    created_at = DateTimeField(default=lambda: datetime.now(timezone.utc))

    meta = {
        "indexes": [
            {"fields": ["user", "scope", "subject", "-created_at"]},
            {"fields": ["user", "scope", "course", "-created_at"]},
        ]
    }
