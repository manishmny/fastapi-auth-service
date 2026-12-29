import json
from typing import Optional

from app.core.redis import cache_set, cache_get, cache_delete

# ── Students cache ────────────────────────────
async def cache_students(branch_id: str, data: list, ttl: int = 300):
    key = f"students:branch:{branch_id}"
    await cache_set(key, json.dumps(data), ttl)

async def get_cached_students(branch_id: str) -> Optional[list]:
    val = await cache_get(f"students:branch:{branch_id}")
    return json.loads(val) if val else None

async def invalidate_students(branch_id: str):
    await cache_delete(f"students:branch:{branch_id}")

# ── Classes / schedule cache ──────────────────
async def cache_class_schedule(branch_id: str, data: list, ttl: int = 600):
    key = f"schedule:branch:{branch_id}"
    await cache_set(key, json.dumps(data), ttl)

async def get_cached_schedule(branch_id: str) -> Optional[list]:
    val = await cache_get(f"schedule:branch:{branch_id}")
    return json.loads(val) if val else None

# ── RBAC permissions cache ────────────────────
async def cache_user_permissions(user_id: str, perms: dict, ttl: int = 900):
    await cache_set(f"perms:{user_id}", json.dumps(perms), ttl)

async def get_cached_permissions(user_id: str) -> Optional[dict]:
    val = await cache_get(f"perms:{user_id}")
    return json.loads(val) if val else None

async def invalidate_user_permissions(user_id: str):
    await cache_delete(f"perms:{user_id}")

# ── Reminder dedup — scheduler ────────────────
async def mark_reminder_sent(class_id: str, student_id: str, ttl: int = 7200):
    """Prevent duplicate reminders from scheduler — 2hr window"""
    key = f"reminder_sent:{class_id}:{student_id}"
    await cache_set(key, "1", ttl)

async def was_reminder_sent(class_id: str, student_id: str) -> bool:
    val = await cache_get(f"reminder_sent:{class_id}:{student_id}")
    return val is not None
