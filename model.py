"""
Entity models for the Intelligence Hub Platform.
Core data structures representing platform entities across different domains.
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Account:
    """Represents a platform user account"""
    username: str
    role: str

    def has_cyber_role(self) -> bool:
        """Check if user has cybersecurity analyst privileges"""
        return self.role == "cyber_analyst"

    def has_data_role(self) -> bool:
        """Check if user has data scientist privileges"""
        return self.role == "data_scientist"

    def has_admin_role(self) -> bool:
        """Check if user has IT administrator privileges"""
        return self.role == "it_admin"


@dataclass
class CyberIncident:
    """Represents a cybersecurity incident record"""
    incident_id: int
    timestamp: str
    severity: str
    category: str
    status: str
    description: str

    def is_phishing_attack(self) -> bool:
        """Determine if incident is phishing-related"""
        return self.category.lower() == "phishing"

    def requires_attention(self) -> bool:
        """Check if incident is still active or being worked on"""
        active_states = ["open", "in progress"]
        return self.status.lower() in active_states

    def extract_date(self) -> Optional[datetime.date]:
        """Parse and return the incident date"""
        try:
            date_portion = self.timestamp.split(" ")[0]
            return datetime.fromisoformat(date_portion).date()
        except Exception:
            return None


@dataclass
class Dataset:
    """Represents metadata for a data science dataset"""
    dataset_id: int
    name: str
    rows: int
    columns: int
    uploaded_by: str
    upload_date: str

    def exceeds_size_threshold(self, min_rows: int = 100000) -> bool:
        """Check if dataset qualifies as large based on row count"""
        return self.rows >= min_rows

    def generate_summary(self) -> str:
        """Create a descriptive summary string"""
        return f"{self.name}: {self.rows} rows × {self.columns} columns (uploaded by {self.uploaded_by})"


@dataclass
class SupportTicket:
    """Represents an IT support ticket"""
    ticket_id: int
    priority: str
    description: str
    status: str
    assigned_to: str
    created_at: str
    resolution_time_hours: float

    def awaiting_user_response(self) -> bool:
        """Check if ticket is pending user action"""
        return self.status.lower() == "waiting for user"

    def has_extended_resolution(self, max_hours: float = 48.0) -> bool:
        """Determine if resolution time exceeds acceptable threshold"""
        return self.resolution_time_hours >= max_hours