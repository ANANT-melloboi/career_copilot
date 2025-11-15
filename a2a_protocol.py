"""
A2A (Agent-to-Agent) Protocol Implementation
This module defines the communication protocol between agents in the system.
"""

import json
import uuid
from datetime import datetime
from typing import Dict, Any, Optional
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class A2AMessage:
    """Represents a message exchanged between agents."""
    
    def __init__(self, sender: str, receiver: str, content: Dict[str, Any], 
                 msg_type: str = "request", conversation_id: Optional[str] = None):
        self.message_id = str(uuid.uuid4())
        self.sender = sender
        self.receiver = receiver
        self.content = content
        self.msg_type = msg_type  # request, response, notification
        self.timestamp = datetime.now().isoformat()
        self.conversation_id = conversation_id or str(uuid.uuid4())
        
    def to_dict(self) -> Dict[str, Any]:
        """Convert message to dictionary format."""
        return {
            "message_id": self.message_id,
            "sender": self.sender,
            "receiver": self.receiver,
            "content": self.content,
            "msg_type": self.msg_type,
            "timestamp": self.timestamp,
            "conversation_id": self.conversation_id
        }
        
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'A2AMessage':
        """Create message from dictionary format."""
        msg = cls(
            sender=data["sender"],
            receiver=data["receiver"],
            content=data["content"],
            msg_type=data.get("msg_type", "request"),
            conversation_id=data.get("conversation_id")
        )
        msg.message_id = data.get("message_id", msg.message_id)
        msg.timestamp = data.get("timestamp", msg.timestamp)
        return msg

class A2AProtocol:
    """Implements the Agent-to-Agent communication protocol."""
    
    def __init__(self):
        self.message_queue = []
        self.conversations = {}
        
    def send_message(self, message: A2AMessage) -> bool:
        """Send a message between agents."""
        try:
            # Add to message queue
            self.message_queue.append(message.to_dict())
            
            # Track conversation
            conv_id = message.conversation_id
            if conv_id not in self.conversations:
                self.conversations[conv_id] = []
            self.conversations[conv_id].append(message.to_dict())
            
            logger.info(f"Message sent from {message.sender} to {message.receiver}")
            return True
        except Exception as e:
            logger.error(f"Error sending message: {str(e)}")
            return False
            
    def receive_messages(self, agent_name: str) -> list:
        """Retrieve messages for a specific agent."""
        received = []
        remaining = []
        
        for msg_dict in self.message_queue:
            if msg_dict["receiver"] == agent_name:
                received.append(A2AMessage.from_dict(msg_dict))
            else:
                remaining.append(msg_dict)
                
        # Update message queue
        self.message_queue = remaining
        return received
        
    def get_conversation_history(self, conversation_id: str) -> list:
        """Get the full history of a conversation."""
        return self.conversations.get(conversation_id, [])
        
    def broadcast_message(self, sender: str, content: Dict[str, Any], 
                         receivers: list, msg_type: str = "notification") -> bool:
        """Broadcast a message to multiple agents."""
        success = True
        for receiver in receivers:
            message = A2AMessage(sender, receiver, content, msg_type)
            if not self.send_message(message):
                success = False
        return success

# Global protocol instance
protocol = A2AProtocol()

def send_a2a_message(sender: str, receiver: str, content: Dict[str, Any], 
                     msg_type: str = "request") -> bool:
    """Helper function to send an A2A message."""
    message = A2AMessage(sender, receiver, content, msg_type)
    return protocol.send_message(message)

def receive_a2a_messages(agent_name: str) -> list:
    """Helper function to receive A2A messages."""
    return protocol.receive_messages(agent_name)

def get_conversation_history(conversation_id: str) -> list:
    """Helper function to get conversation history."""
    return protocol.get_conversation_history(conversation_id)