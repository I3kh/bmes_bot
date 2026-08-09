from aiogram import Router
from .common import common_router
from .courses import courses_router
from .enroll import enroll_router
from .ai_dialog import ai_router

main_router = Router()

# Routerlarni to'g'ri tartibda ulash (FSM routerlari birinchi o'rinda)
main_router.include_router(enroll_router)
main_router.include_router(common_router)
main_router.include_router(courses_router)
main_router.include_router(ai_router)
