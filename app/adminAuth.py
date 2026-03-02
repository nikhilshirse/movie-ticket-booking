from django.shortcuts import redirect

def adminAuth(view_func):
    def wrapper(request, *args, **kwargs):
        if request.session.get('email') and request.session.get('role')=="admin":
            return view_func(request, *args, **kwargs)
        else:
            return redirect('/login')
    return wrapper
