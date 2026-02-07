import logging 
import json

# getLogger => get the logger object
logger = logging.getLogger('audit-ai')

#setLevel is used for which log will be displayed in the logger file
#higher level of logger will be automatically show from the given data
logger.setLevel(logging.INFO)

#FileHandler()- it is used to set the file in which log information will be shown
handler = logging.FileHandler('events.log')

#logger data formatter (How data is show in the logger file of events.log)
handler.setFormatter(logging.Formatter('%{message}s'))

#Now set the handler for logger
logger.addHandler(handler)

#Function is intialized to use the logger
def log_event(event: str,payload: dict):
    logger.info(json.dumps({
        "event": event,
        **payload
    }))


#It is Fully explained (Done)
