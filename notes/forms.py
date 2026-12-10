from django import forms

class NoteForm(forms.Form):
    title = forms.CharField(max_length=200)

    # FLAW 4: Missing input length validation
    # content = forms.CharField(widget=forms.Textarea)

    # FIX 4: Limit the maximum length of the input
    # content = forms.CharField(widget=forms.Textarea, max_length=5000)
