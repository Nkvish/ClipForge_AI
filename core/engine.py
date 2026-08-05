import time

from core.logger import logger
from core.database import database

from workers.erp_worker import erp_worker


class Engine:

    def start(self):

        logger.info("Initializing database")

        database.initialize()

        logger.info("Engine started")

        while True:

            logger.info("Checking ERP...")

            erp_worker.process()

            logger.info("Sleeping 60 seconds...")

            time.sleep(60)