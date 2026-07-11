from rest_framework import serializers
from rest_framework.validators import UniqueValidator
from .models import Course, Lesson

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'title', 'author']

class LessonSerializer(serializers.ModelSerializer):
    title = serializers.CharField(
        validators=[UniqueValidator(queryset=Lesson.objects.all(), message="Bu nom band")]
    )
    
    created = serializers.DateTimeField(read_only=True)
    secret_code = serializers.CharField(write_only=True)
    
    course_title = serializers.SerializerMethodField()
    course = CourseSerializer()

    class Meta:
        model = Lesson
        fields = ['id', 'course', 'course_title', 'title', 'price', 'sale_price', 'year', 'created', 'secret_code']

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Narx 0 dan katta bo'lsin")
        return value

    def validate_year(self, value):
        if not (1900 < value < 2026):
            raise serializers.ValidationError("Yil 1900-2026 orasida bo'lsin")
        return value

    def validate(self, data):
        if data.get("sale_price") > data.get("price"):
            raise serializers.ValidationError("Chegirma narxi asl narxdan katta bo'lmasin")
        return data

    def get_course_title(self, obj):
        return obj.course.title

    def create(self, validated_data):
        course_data = validated_data.pop('course')
        course, created = Course.objects.get_or_create(**course_data)
        lesson = Lesson.objects.create(course=course, **validated_data)
        return lesson

class CourseDetailSerializer(serializers.ModelSerializer):
    lessons = LessonSerializer(many=True, read_only=True)

    class Meta:
        model = Course
        fields = ['id', 'title', 'author', 'lessons']
        