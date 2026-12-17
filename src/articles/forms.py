from django import forms

from .models import Comment


class ArticleShareForm(forms.Form):
    sender_name = forms.CharField(max_length=25, label="Имя отправителя")
    sender_email = forms.EmailField(label="Почта отправителя")
    recipient_email = forms.EmailField(label="Почта получателя")
    sender_comments = forms.CharField(
        required=False, widget=forms.Textarea, label="Комментарии"
    )


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["name", "email", "body"]
