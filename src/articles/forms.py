from django import forms


class ArticleEmailForm(forms.Form):
    sender_name = forms.CharField(max_length=25)
    sender_email = forms.EmailField()
    recipient_email = forms.EmailField()
    sender_comments = forms.CharField(required=False, widget=forms.Textarea)
