from mongoengine import Document,StringField,IntField,DictField,DateTimeField,BooleanField,ReferenceField,NULLIFY
from datetime import datetime,timezone
from Models.initialOnboardingTest import InitialOnboardingTest

class Course(Document):
    meta = {"strict": False}
    initialOnboardingTest=ReferenceField(InitialOnboardingTest,reverse_delete_rule=NULLIFY)
    psychometricTest=ReferenceField(InitialOnboardingTest,reverse_delete_rule=NULLIFY)
    iqTest=ReferenceField(InitialOnboardingTest,reverse_delete_rule=NULLIFY)
    name = StringField(required=True,unique=True)
    key = StringField(required=True, unique=True)
    board = StringField()
    class_name = StringField()
    institution_type = StringField(choices=["school", "college", "both"], default="both")
    is_deleted = BooleanField(default=False)
    active_recall_interval_days= IntField(default=0)
    total_number_quizes = IntField(default=5)
    pass_percentage = IntField(default=80)
    downgrade_percentage = IntField(default=50)
    bloom_layers = DictField(default=lambda: {
        "remembering": {"enabled": True, "percentage": 30},
        "understanding": {"enabled": True, "percentage": 40},
        "apply": {"enabled": True, "percentage": 30},
        "hots": {"enabled": False, "percentage": 0},
    })
    publish=BooleanField(default=False)
    created_by=StringField()
    updated_by = StringField()
    created_at = DateTimeField(default=lambda: datetime.now(timezone.utc))
    updated_at = DateTimeField(default=lambda: datetime.now(timezone.utc))


    def save(self, *args, **kwargs):
        self.updated_at = datetime.now(timezone.utc)
        return super(Course, self).save(*args, **kwargs)



    def to_json(self):
        return {
            "id": str(self.id),
            "name": self.name,
            "key": self.key,
            "publish": self.publish,
            "initialOnboardingTest":str(self.initialOnboardingTest.id) if self.initialOnboardingTest else None,
            "psychometricTest":str(self.psychometricTest.id) if self.psychometricTest else None,
            "iqTest":str(self.iqTest.id) if self.iqTest else None,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "active_recall_interval_days":self.active_recall_interval_days,
            "total_number_quizes": getattr(self, 'total_number_quizes', 5),
            "pass_percentage": getattr(self, 'pass_percentage', 80),
            "downgrade_percentage": getattr(self, 'downgrade_percentage', 50),
            "bloom_layers": getattr(self, 'bloom_layers', None) or {
                "remembering": {"enabled": True, "percentage": 30},
                "understanding": {"enabled": True, "percentage": 40},
                "apply": {"enabled": True, "percentage": 30},
                "hots": {"enabled": False, "percentage": 0},
            },
            "board": self.board if getattr(self, 'board', None) else "",
            "class_name": self.class_name if getattr(self, 'class_name', None) else "",
            "institution_type": getattr(self, 'institution_type', None) or "both",
        }
