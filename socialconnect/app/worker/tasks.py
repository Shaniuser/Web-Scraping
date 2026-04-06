from celery import Task

from app.worker.celery_app import celery_app
from app.db.session import async_session_maker


@celery_app.task(bind=True, base=Task)
def send_welcome_email(self, user_id: int, email: str):
    """
    Background task to send welcome email to new users.
    This simulates a long-running operation.
    """
    import asyncio
    from app.core.connection_manager import manager

    # Simulate email sending delay
    import time
    time.sleep(2)

    # In a real application, you would integrate with an email service
    print(f"Sending welcome email to {email} (user_id: {user_id})")

    # Optionally notify the user via WebSocket
    # asyncio.run(manager.send_personal_message(
    #     f"Welcome email sent to {email}", 
    #     user_id
    # ))

    return {"status": "success", "message": f"Welcome email sent to {email}"}


@celery_app.task(bind=True, base=Task)
def process_post_notifications(self, post_id: int, follower_ids: list):
    """
    Background task to notify followers about a new post.
    """
    import asyncio
    from app.core.connection_manager import manager

    print(f"Processing notifications for post {post_id} to {len(follower_ids)} followers")

    # Send notifications to all followers
    for follower_id in follower_ids:
        asyncio.run(manager.send_personal_message(
            f"New post available! Post ID: {post_id}",
            follower_id
        ))

    return {"status": "success", "processed_count": len(follower_ids)}
