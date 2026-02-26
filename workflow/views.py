from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .forms import RequestForm
from .models import RequestDecision, Request
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.views.decorators.http import require_POST

def is_reviewer(user):
    return user.is_authenticated and user.groups.filter(name="Reviewer").exists()

@login_required
def dashboard(request):
    return render(request, "workflow/dashboard.html")


@login_required
def new_request(request):
    if request.method == "POST":
        form = RequestForm(request.POST)
        if form.is_valid():
            new_request = form.save(commit=False)
            new_request.created_by = request.user
            new_request.save()

            # Create audit log entry
            RequestDecision.objects.create(
                request=new_request,
                action="SUBMITTED",
                actor=request.user,
            )

            return redirect("dashboard")
    else:
        form = RequestForm()

    return render(request, "workflow/request_form.html", {"form": form})


@login_required
def my_requests(request):
    requests = Request.objects.filter(created_by=request.user).order_by("-created_at")
    return render(request, "workflow/request_list_mine.html", {"requests": requests})



@login_required
def request_detail(request, request_id):
    req = get_object_or_404(Request, id=request_id)

    # permission rule (keep as-is for now)
    if req.created_by != request.user and not is_reviewer(request.user) and not request.user.is_staff:
        return HttpResponse("Not authorized", status=403)

    decisions = req.decisions.all()
    is_reviewer_user = is_reviewer(request.user)

    return render(
        request,
        "workflow/request_detail.html",
        {
            "req": req,
            "decisions": decisions,
            "is_reviewer_user": is_reviewer_user,
        },
    )


    
    
@login_required
def review_queue(request):
    if not is_reviewer(request.user):
        return HttpResponse("Not authorized", status=403)

    pending_requests = Request.objects.filter(status=Request.Status.PENDING).order_by("-created_at")
    return render(request, "workflow/review_queue.html", {"requests": pending_requests})
    


@login_required
@require_POST
def approve_request(request, request_id):
    if not is_reviewer(request.user):
        return HttpResponse("Not authorized", status=403)

    req = get_object_or_404(Request, id=request_id)
    if req.status != Request.Status.PENDING:
        return HttpResponse("Only pending requests can be approved.", status=400)

    comment = request.POST.get("comment", "").strip()

    req.status = Request.Status.APPROVED
    req.reviewed_by = request.user
    req.reviewed_at = timezone.now()
    req.save()

    RequestDecision.objects.create(
        request=req,
        action="APPROVED",
        actor=request.user,
        comment=comment,
    )

    return redirect("request_detail", request_id=req.id)


@login_required
@require_POST
def reject_request(request, request_id):
    if not is_reviewer(request.user):
        return HttpResponse("Not authorized", status=403)

    req = get_object_or_404(Request, id=request_id)
    if req.status != Request.Status.PENDING:
        return HttpResponse("Only pending requests can be rejected.", status=400)

    comment = request.POST.get("comment", "").strip()

    req.status = Request.Status.REJECTED
    req.reviewed_by = request.user
    req.reviewed_at = timezone.now()
    req.save()

    RequestDecision.objects.create(
        request=req,
        action="REJECTED",
        actor=request.user,
        comment=comment,
    )

    return redirect("request_detail", request_id=req.id)
