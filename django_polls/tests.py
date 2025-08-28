import datetime
from django.utils import timezone
from django.test import TestCase
from django.urls import reverse

from .models import Question

# Create your tests here.
def create_question(question_text,days):
    time = timezone.now() + datetime.timedelta(days=days)
    return Question.objects.create(question_text=question_text, pub_date=time)

class QuestionIndexViewTests(TestCase):
  def test_no_questions(self):
    response = self.client.get(reverse('polls:index'))
    self.assertEqual(response.status_code, 200)
    self.assertContains(response, "No polls are available.")
    self.assertQuerySetEqual(response.context['latest_question_list'], [])
    
  def test_past_question(self):
    question = create_question(question_text="Past question.", days=-30)
    response = self.client.get(reverse('polls:index'))
    self.assertQuerySetEqual(
        response.context['latest_question_list'],
        [question],
    )
    
  def test_future_question(self):
    create_question(question_text="Future question.", days=30)
    response = self.client.get(reverse('polls:index'))
    self.assertContains(response, "No polls are available.")
    self.assertQuerySetEqual(
        response.context['latest_question_list'],
        [],
    )

class QuestionDetailViewTests(TestCase):
  def test_future_question(self):
    future_question = create_question(question_text="Future question.", days=30)
    response = self.client.get(reverse('polls:detail', args=(future_question.id,)))
    self.assertEqual(response.status_code, 404)
    
  def test_past_question(self):
    past_question = create_question(question_text="Past question.", days=-30)
    response = self.client.get(reverse('polls:detail', args=(past_question.id,)))
    self.assertEqual(response.status_code, 200)
    

class QuestionResultsViewTests(TestCase):
  def test_future_question(self):
    future_question = create_question(question_text="Future question.", days=30)
    response = self.client.get(reverse('polls:results', args=(future_question.id,)))
    self.assertEqual(response.status_code, 404)

  def test_past_question(self):
    past_question = create_question(question_text="Past question.", days=-30)
    response = self.client.get(reverse('polls:results', args=(past_question.id,)))
    self.assertEqual(response.status_code, 200)
