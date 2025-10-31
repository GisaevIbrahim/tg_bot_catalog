from aiogram import Router

from dir_start.handler_start import router as start
from dir_add.handler_add import router as add
from dir_show.dir_main_menu_show.handler_main_menu_show import router as main_menu_show
from dir_show.handler_show_all_dresses import router as all_dresses
from dir_show.handler_show_by_id import router as by_id
from dir_show.dir_show_by_size.handler_back_for_show_by_size import router as back_for_by_size
from dir_show.dir_show_by_size.handler_show_by_size import router as show_by_size
from dir_show.dir_main_menu_show.handler_back_to_start_for_show_menu import router as back_to_start


router = Router()
router.include_routers(start, add, all_dresses, by_id, back_for_by_size, show_by_size, back_to_start, main_menu_show)
