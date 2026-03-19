from rest_framework import serializers
from .models import Question, Choice

class ChoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model=Choice
        fields=['id', 'text', 'is_correct', 'question']


class QuestionSerializer(serializers.ModelSerializer):

    choices=ChoiceSerializer(many=True, read_only=True)

    class Meta:
        model=Question
        fields=['id', 'text', 'created_at', 'choices']
