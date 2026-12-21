from mongoengine import Document,StringField,ReferenceField,DateTimeField,BooleanField,IntField
from datetime import datetime,timezone
from Models.course import Course
from Models.subject import Subject


class Topic(Document):
    course = ReferenceField(Course, required=True)
    subject = ReferenceField(Subject, required=True)
    name = StringField(required=True)
    key = StringField(required=True, unique=True)
    is_deleted = BooleanField(default=False)
    active_recall_interval_days= IntField(default=1)
    created_by=StringField()
    updated_by = StringField()
    total_number_quizes=IntField(default=5)
    remembering_percentage=IntField(default=30)
    understanding_percentage=IntField(default=40)
    apply_percentage=IntField(default=30)
    created_at = DateTimeField(default=lambda: datetime.now(timezone.utc))
    updated_at = DateTimeField(default=lambda: datetime.now(timezone.utc))

    def save(self, *args, **kwargs):
        self.updated_at = datetime.now(timezone.utc)
        return super(Topic, self).save(*args, **kwargs)
    
    def to_json(self):
        return {
            "id": str(self.id),
            # "course": self.course.to_json() if self.course else None,
            # "subject": self.subject.to_json() if self.subject else None,
            "name": self.name,
            "key": self.key,
            "is_deleted": self.is_deleted,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "active_recall_interval_days":self.active_recall_interval_days,
            "total_number_quizes":self.total_number_quizes,
            "remembering_percentage": getattr(self, 'remembering_percentage', 30) if getattr(self, 'remembering_percentage', None) is not None else 30,
            "understanding_percentage": getattr(self, 'understanding_percentage', 40) if getattr(self, 'understanding_percentage', None) is not None else 40,
            "apply_percentage": getattr(self, 'apply_percentage', 30) if getattr(self, 'apply_percentage', None) is not None else 30,
        }
    