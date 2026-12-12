from courses.models import Module
from lessons.models import Lesson
from progress.models import LessonProgress


def resume_lesson_for_user(user):
    last = (
        LessonProgress.objects.filter(user=user)
        .exclude(status=LessonProgress.Status.COMPLETED)
        .select_related("lesson", "lesson__module")
        .order_by("-updated_at")
        .first()
    )
    if last:
        return last.lesson

    last_completed = (
        LessonProgress.objects.filter(user=user, status=LessonProgress.Status.COMPLETED)
        .select_related("lesson", "lesson__module")
        .order_by("-updated_at")
        .first()
    )
    if last_completed:
        nxt = (
            Lesson.objects.filter(
                module=last_completed.lesson.module,
                order__gt=last_completed.lesson.order,
                is_published=True,
            )
            .order_by("order")
            .first()
        )
        if nxt:
            return nxt
        nxt_module = (
            Module.objects.filter(order__gt=last_completed.lesson.module.order)
            .order_by("order")
            .first()
        )
        if nxt_module:
            return nxt_module.lessons.filter(is_published=True).order_by("order").first()

    return (
        Lesson.objects.filter(is_published=True)
        .select_related("module")
        .order_by("module__order", "order")
        .first()
    )
