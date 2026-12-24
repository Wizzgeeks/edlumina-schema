
from Models.course import Course
from mongoengine import Document,StringField,ReferenceField,DateTimeField,BooleanField,CASCADE,IntField,DictField
from datetime import datetime,timezone

class Subject(Document):
    course = ReferenceField(Course, required=True,reverse_delete_rule=CASCADE)
    name = StringField(required=True)
    key = StringField(required=True, unique=True)
    is_deleted = BooleanField(default=False)
    active_recall_interval_days= IntField(default=1)
    total_number_quizes=IntField(default=5)
    pass_percentage=IntField(default=80)
    downgrade_percentage=IntField(default=50)
    bloom_layers=DictField(default=lambda: {
        "remembering": {"enabled": True, "percentage": 30},
        "understanding": {"enabled": True, "percentage": 40},
        "apply": {"enabled": True, "percentage": 30},
        "hots": {"enabled": False, "percentage": 0},
    })

    created_by=StringField()
    updated_by = StringField()
    created_at = DateTimeField(default=lambda: datetime.now(timezone.utc))
    updated_at = DateTimeField(default=lambda: datetime.now(timezone.utc))

    def save(self, *args, **kwargs):
        self.updated_at = datetime.now(timezone.utc)
        return super(Subject, self).save(*args, **kwargs)



    def to_json(self):
        return {
            "id": str(self.id),
            # "course": self.course.to_json() if self.course else None,
            "name": self.name,
            "key": self.key,
            "is_deleted": self.is_deleted,
            "total_number_quizes": self.total_number_quizes,
            "pass_percentage": getattr(self, 'pass_percentage', 80) if getattr(self, 'pass_percentage', None) is not None else 80,
            "downgrade_percentage": getattr(self, 'downgrade_percentage', 50) if getattr(self, 'downgrade_percentage', None) is not None else 50,
            "bloom_layers": getattr(self, 'bloom_layers', None) or {
                "remembering": {"enabled": True, "percentage": 30},
                "understanding": {"enabled": True, "percentage": 40},
                "apply": {"enabled": True, "percentage": 30},
                "hots": {"enabled": False, "percentage": 0},
            },
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }