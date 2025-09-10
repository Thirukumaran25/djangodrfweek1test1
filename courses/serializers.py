from rest_framework import serializers
from .models import Course, Instructor

class InstructorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Instructor
        fields = '__all__'

class CourseSerializer(serializers.ModelSerializer):
    instructor = InstructorSerializer(read_only=True)
    instructor_id = serializers.PrimaryKeyRelatedField(
        queryset=Instructor.objects.all(), source='instructor', write_only=True
    )
    total_lessons = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = [
            'id',
            'title',
            'description',
            'start_date',
            'end_date',
            'is_active',
            'instructor',
            'instructor_id',
            'total_lessons',  # 👈 add here
        ]

    def get_total_lessons(self, obj):
        # Replace this logic with actual count from related model
        # For now, just returning a mock value
        return 10
