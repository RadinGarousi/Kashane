from django.contrib.auth.forms import AuthenticationForm


def set_persian_labels(form):
    # Password Field
    form.fields["password"].strip = True
    form.fields["password"].label = "رمزعبور"
    # Username Field
    form.fields["username"].label = "نام کاربری"

class UserLoginForm(AuthenticationForm):
    error_messages = {
        "invalid_login": "رمزعبور یا نام کاربری اشتباه است",
        "inactive": "رمزعبور یا نام کاربری اشتباه است"
    }

    def __init__(self, request, *args, **kwargs):
        super().__init__(request, *args, **kwargs)
        set_persian_labels(self) # set persian label
