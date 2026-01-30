import logging
from datetime import datetime
import json

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('auth_app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

def log_auth_event(event_type: str, user_email: str = None, ip_address: str = None, success: bool = True, details: dict = None):
    """
    Log authentication events for monitoring and security purposes
    """
    event_data = {
        "timestamp": datetime.utcnow().isoformat(),
        "event_type": event_type,
        "user_email": user_email,
        "ip_address": ip_address,
        "success": success,
        "details": details
    }

    logger.info(json.dumps(event_data))

def log_security_event(event_type: str, user_email: str = None, ip_address: str = None, severity: str = "medium", details: dict = None):
    """
    Log security-related events with higher priority
    """
    event_data = {
        "timestamp": datetime.utcnow().isoformat(),
        "event_type": event_type,
        "user_email": user_email,
        "ip_address": ip_address,
        "severity": severity,
        "details": details
    }

    if severity.lower() == "high":
        logger.error(json.dumps(event_data))
    else:
        logger.warning(json.dumps(event_data))