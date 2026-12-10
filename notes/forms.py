from django import forms

class NoteForm(forms.Form):
    title = forms.CharField(max_length=200)

    # FLAW 3: Missing input length validation
    content = forms.CharField(widget=forms.Textarea)

    # FIX 3: Add input length validation
    # content = forms.CharField(widget=forms.Textarea, max_length=5000)
