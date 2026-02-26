def reviewer_flag(request):
    user = request.user
    is_reviewer_user = user.is_authenticated and user.groups.filter(name="Reviewer").exists()
    return {"is_reviewer_user": is_reviewer_user}
