from .inline import router as inline_router
from .button import router as button_router
from .private import router as private_router

routers = [
    inline_router,
    button_router,
    private_router,
] 