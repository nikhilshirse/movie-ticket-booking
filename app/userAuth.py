from django.shortcuts import redirect

def userAuth(view_func):
    def wrapper(request, *args, **kwargs):
        if request.session.get('email') and request.session.get('role')=="user":
            return view_func(request, *args, **kwargs)
        else:
            return redirect('/login')
    return wrapper
