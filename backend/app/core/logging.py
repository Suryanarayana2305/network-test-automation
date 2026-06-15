"""Structured Logging Configuration"""
import logging
import logging.handlers
import json
from datetime import datetime
from typing import Optional
from pythonjsonlogger import jsonlogger
from app.config import get_settings


class CustomJsonFormatter(jsonlogger.JsonFormatter):
    """Custom JSON formatter for structured logging"""
    
    def add_fields(self, log_record, record, message_dict):
        """Add custom fields to log record"""
        super(CustomJsonFormatter, self).add_fields(log_record, record, message_dict)
        
        # Add timestamp
        log_record['timestamp'] = datetime.utcnow().isoformat()
        
        # Add log level
        log_record['level'] = record.levelname
        
        # Add logger name
        log_record['logger'] = record.name
        
        # Add module and function
        log_record['module'] = record.module
        log_record['function'] = record.funcName
        log_record['line'] = record.lineno
        
        # Add thread and process info
        log_record['thread_id'] = record.thread
        log_record['thread_name'] = record.threadName
        log_record['process_id'] = record.process
        
        # Add exception info if present
        if record.exc_info:
            log_record['exception'] = self.format_exception(record.exc_info)


class TextFormatter(logging.Formatter):
    """Custom text formatter for human-readable logs"""
    
    COLORS = {
        'DEBUG': '\033[36m',      # Cyan
        'INFO': '\033[32m',       # Green
        'WARNING': '\033[33m',    # Yellow
        'ERROR': '\033[31m',      # Red
        'CRITICAL': '\033[35m',   # Magenta
        'RESET': '\033[0m',       # Reset
    }
    
    def format(self, record):
        """Format log record"""
        levelname = record.levelname
        timestamp = datetime.fromtimestamp(record.created).isoformat()
        
        # Add color if in terminal
        if hasattr(logging.StreamHandler, 'terminator'):
            color = self.COLORS.get(levelname, '')
            reset = self.COLORS['RESET']
            levelname = f"{color}{levelname}{reset}"
        
        # Format the log message
        message = f"[{timestamp}] {levelname} [{record.name}:{record.funcName}:{record.lineno}] {record.getMessage()}"
        
        # Add exception info if present
        if record.exc_info:
            message += f"\n{self.formatException(record.exc_info)}"
        
        return message


def setup_logging():
    """Configure application logging"""
    settings = get_settings()
    
    # Create root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, settings.LOG_LEVEL))
    
    # Remove existing handlers
    for handler in root_logger.handlers[:]:
        root_logger.removeHandler(handler)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(getattr(logging, settings.LOG_LEVEL))
    
    if settings.LOG_FORMAT == "json":
        console_formatter = CustomJsonFormatter('%(message)s')
    else:
        console_formatter = TextFormatter()
    
    console_handler.setFormatter(console_formatter)
    root_logger.addHandler(console_handler)
    
    # File handler (if configured)
    if settings.LOG_FILE:
        file_handler = logging.handlers.RotatingFileHandler(
            settings.LOG_FILE,
            maxBytes=settings.LOG_MAX_BYTES,
            backupCount=settings.LOG_BACKUP_COUNT
        )
        file_handler.setLevel(getattr(logging, settings.LOG_LEVEL))
        
        if settings.LOG_FORMAT == "json":
            file_formatter = CustomJsonFormatter('%(message)s')
        else:
            file_formatter = TextFormatter()
        
        file_handler.setFormatter(file_formatter)
        root_logger.addHandler(file_handler)
    
    # Set specific loggers
    logging.getLogger("sqlalchemy").setLevel(logging.WARNING)
    logging.getLogger("urllib3").setLevel(logging.WARNING)
    logging.getLogger("paramiko").setLevel(logging.WARNING)
    
    return root_logger


def get_logger(name: str) -> logging.Logger:
    """Get logger instance"""
    return logging.getLogger(name)
