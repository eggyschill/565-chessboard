from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .board import MoveError, check_move, normalize_square


def square_box(placeholder):
    return forms.TextInput(attrs={
        "class": "form-control mr-2 square-input",
        "placeholder": placeholder,
        "autocomplete": "off",
    })


class MoveForm(forms.Form):
    src = forms.CharField(widget=square_box("e2"), error_messages={"required": "Enter a source square."})
    dst = forms.CharField(widget=square_box("e4"), error_messages={"required": "Enter a destination square."})

    def __init__(self, *args, board=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.board = board

    def clean_src(self):
        try:
            return normalize_square(self.cleaned_data["src"])
        except MoveError as e:
            raise forms.ValidationError(str(e))

    def clean_dst(self):
        try:
            return normalize_square(self.cleaned_data["dst"])
        except MoveError as e:
            raise forms.ValidationError(str(e))

    def clean(self):
        cleaned = super().clean()
        src = cleaned.get("src")
        dst = cleaned.get("dst")
        if src and dst and self.board is not None:
            try:
                check_move(self.board, src, dst)
            except MoveError as e:
                raise forms.ValidationError(str(e))
        return cleaned


class JoinForm(UserCreationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"
