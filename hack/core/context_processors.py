def upcoming_count(request):
    if not request.user.is_authenticated:
        return {}
    return {'upcoming_count': len(request.user.upcoming_birthdays())}
