"""
Memory Management System for AI Career Co-Pilot
This module handles session and memory management for personalized career guidance.
"""

import json
import pickle
from typing import Dict, Any, List
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SessionManager:
    """Manages user sessions and their data."""
    
    def __init__(self):
        self.sessions = {}
        
    def create_session(self, user_id: str) -> str:
        """Create a new session for a user."""
        session_id = f"{user_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        self.sessions[session_id] = {
            "user_id": user_id,
            "created_at": datetime.now().isoformat(),
            "last_accessed": datetime.now().isoformat(),
            "data": {}
        }
        logger.info(f"Created session {session_id} for user {user_id}")
        return session_id
        
    def get_session(self, session_id: str) -> Dict[str, Any] | None:
        """Retrieve session data."""
        if session_id in self.sessions:
            self.sessions[session_id]["last_accessed"] = datetime.now().isoformat()
            return self.sessions[session_id]
        return None
        
    def update_session(self, session_id: str, data: Dict[str, Any]) -> bool:
        """Update session data."""
        if session_id in self.sessions:
            self.sessions[session_id]["data"].update(data)
            self.sessions[session_id]["last_accessed"] = datetime.now().isoformat()
            return True
        return False
        
    def delete_session(self, session_id: str) -> bool:
        """Delete a session."""
        if session_id in self.sessions:
            del self.sessions[session_id]
            return True
        return False
        
    def list_sessions(self, user_id: str) -> List[str]:
        """List all sessions for a user."""
        return [sid for sid, session in self.sessions.items() 
                if session["user_id"] == user_id]

class MemoryManager:
    """Manages persistent memory for user interactions and preferences."""
    
    def __init__(self, storage_file: str = "career_memory.pkl"):
        self.storage_file = storage_file
        self.memory_store = self._load_memory()
        
    def _load_memory(self) -> Dict[str, Any]:
        """Load memory from storage."""
        try:
            with open(self.storage_file, 'rb') as f:
                return pickle.load(f)
        except FileNotFoundError:
            # Create new memory store if file doesn't exist
            return {}
        except Exception as e:
            logger.warning(f"Error loading memory: {str(e)}. Starting fresh.")
            return {}
            
    def _save_memory(self):
        """Save memory to storage."""
        try:
            with open(self.storage_file, 'wb') as f:
                pickle.dump(self.memory_store, f)
        except Exception as e:
            logger.error(f"Error saving memory: {str(e)}")
            
    def store_user_profile(self, user_id: str, profile: Dict[str, Any]):
        """Store user profile information."""
        if user_id not in self.memory_store:
            self.memory_store[user_id] = {}
            
        self.memory_store[user_id]["profile"] = profile
        self.memory_store[user_id]["profile_updated"] = datetime.now().isoformat()
        self._save_memory()
        logger.info(f"Stored profile for user {user_id}")
        
    def get_user_profile(self, user_id: str) -> Dict[str, Any]:
        """Retrieve user profile information."""
        return self.memory_store.get(user_id, {}).get("profile", {})
        
    def store_interaction(self, user_id: str, interaction: Dict[str, Any]):
        """Store a user interaction."""
        if user_id not in self.memory_store:
            self.memory_store[user_id] = {}
            
        if "interactions" not in self.memory_store[user_id]:
            self.memory_store[user_id]["interactions"] = []
            
        self.memory_store[user_id]["interactions"].append(interaction)
        self.memory_store[user_id]["last_interaction"] = datetime.now().isoformat()
        self._save_memory()
        
    def get_interactions(self, user_id: str) -> List[Dict[str, Any]]:
        """Retrieve user interactions."""
        return self.memory_store.get(user_id, {}).get("interactions", [])
        
    def store_preference(self, user_id: str, key: str, value: Any):
        """Store a user preference."""
        if user_id not in self.memory_store:
            self.memory_store[user_id] = {}
            
        if "preferences" not in self.memory_store[user_id]:
            self.memory_store[user_id]["preferences"] = {}
            
        self.memory_store[user_id]["preferences"][key] = value
        self.memory_store[user_id]["preferences_updated"] = datetime.now().isoformat()
        self._save_memory()
        
    def get_preference(self, user_id: str, key: str, default=None) -> Any:
        """Retrieve a user preference."""
        return self.memory_store.get(user_id, {}).get("preferences", {}).get(key, default)
        
    def get_user_memory(self, user_id: str) -> Dict[str, Any]:
        """Get all memory for a user."""
        return self.memory_store.get(user_id, {})

# Global instances
session_manager = SessionManager()
memory_manager = MemoryManager()

# Helper functions
def create_user_session(user_id: str) -> str:
    """Create a new session for a user."""
    return session_manager.create_session(user_id)

def get_session_data(session_id: str) -> Dict[str, Any] | None:
    """Get data for a session."""
    return session_manager.get_session(session_id)

def update_session_data(session_id: str, data: Dict[str, Any]) -> bool:
    """Update session data."""
    return session_manager.update_session(session_id, data)

def store_user_profile(user_id: str, profile: Dict[str, Any]):
    """Store user profile."""
    memory_manager.store_user_profile(user_id, profile)

def get_user_profile(user_id: str) -> Dict[str, Any]:
    """Get user profile."""
    return memory_manager.get_user_profile(user_id)

def store_user_interaction(user_id: str, interaction: Dict[str, Any]):
    """Store user interaction."""
    memory_manager.store_interaction(user_id, interaction)

def get_user_interactions(user_id: str) -> List[Dict[str, Any]]:
    """Get user interactions."""
    return memory_manager.get_interactions(user_id)