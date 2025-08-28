# Lang Graph Customer Support Agent Implementation
# Author: Langie - Structured and Logical Lang Graph Agent

import json
from typing import Dict, List, Any, Optional, TypedDict
from datetime import datetime
from enum import Enum
import logging
from dataclasses import dataclass, asdict
import asyncio

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class StageMode(Enum):
    DETERMINISTIC = "deterministic"
    NON_DETERMINISTIC = "non_deterministic"
    HUMAN = "human"

class MCPServerType(Enum):
    COMMON = "COMMON"  # Abilities with no external data
    ATLAS = "ATLAS"    # Abilities requiring external system interaction

@dataclass
class CustomerSupportState:
    """State management for customer support workflow"""
    customer_name: str = ""
    email: str = ""
    query: str = ""
    priority: str = ""
    ticket_id: str = ""
    
    # Additional state variables that accumulate across stages
    parsed_request: Dict[str, Any] = None
    extracted_entities: Dict[str, Any] = None
    normalized_fields: Dict[str, Any] = None
    enriched_records: Dict[str, Any] = None
    flags_calculations: Dict[str, Any] = None
    clarification_response: str = ""
    knowledge_base_results: List[Dict] = None
    solution_scores: List[Dict] = None
    escalation_decision: Dict[str, Any] = None
    ticket_updates: Dict[str, Any] = None
    generated_response: str = ""
    api_call_results: List[Dict] = None
    notification_results: Dict[str, Any] = None
    final_payload: Dict[str, Any] = None
    
    # Metadata
    current_stage: str = ""
    stage_history: List[str] = None
    execution_log: List[Dict] = None
    
    def __post_init__(self):
        if self.parsed_request is None:
            self.parsed_request = {}
        if self.extracted_entities is None:
            self.extracted_entities = {}
        if self.normalized_fields is None:
            self.normalized_fields = {}
        if self.enriched_records is None:
            self.enriched_records = {}
        if self.flags_calculations is None:
            self.flags_calculations = {}
        if self.knowledge_base_results is None:
            self.knowledge_base_results = []
        if self.solution_scores is None:
            self.solution_scores = []
        if self.escalation_decision is None:
            self.escalation_decision = {}
        if self.ticket_updates is None:
            self.ticket_updates = {}
        if self.api_call_results is None:
            self.api_call_results = []
        if self.notification_results is None:
            self.notification_results = {}
        if self.final_payload is None:
            self.final_payload = {}
        if self.stage_history is None:
            self.stage_history = []
        if self.execution_log is None:
            self.execution_log = []

@dataclass
class Ability:
    name: str
    description: str
    server_type: MCPServerType
    
class MCPClient:
    """Mock MCP Client for demonstration - connects to Atlas or Common servers"""
    
    def __init__(self, server_type: MCPServerType):
        self.server_type = server_type
        logger.info(f"Initialized MCP Client for {server_type.value} server")
    
    async def execute_ability(self, ability_name: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Execute ability via MCP server"""
        logger.info(f"Executing {ability_name} via {self.server_type.value} server")
        
        # Mock implementations for each ability
        if ability_name == "parse_request_text":
            return {
                "structured_data": {
                    "intent": "billing_inquiry",
                    "urgency": "medium",
                    "category": "account_management"
                }
            }
        elif ability_name == "extract_entities":
            return {
                "product": "premium_subscription",
                "account_id": "ACC_12345",
                "date_mentioned": "2025-01-15"
            }
        elif ability_name == "normalize_fields":
            return {
                "normalized_date": "2025-01-15T00:00:00Z",
                "standard_priority": "P2",
                "ticket_format": f"TKT-{payload.get('ticket_id', '000')}"
            }
        elif ability_name == "enrich_records":
            return {
                "sla_deadline": "2025-01-17T23:59:59Z",
                "customer_tier": "premium",
                "previous_tickets": 3,
                "satisfaction_score": 4.2
            }
        elif ability_name == "add_flags_calculations":
            return {
                "sla_risk": "low",
                "priority_score": 75,
                "escalation_threshold": 90
            }
        elif ability_name == "clarify_question":
            return {
                "clarification_sent": True,
                "question": "Could you please provide your account number for verification?"
            }
        elif ability_name == "extract_answer":
            return {
                "customer_response": "My account number is ACC_12345",
                "response_time": "2025-01-16T10:30:00Z"
            }
        elif ability_name == "knowledge_base_search":
            return {
                "articles": [
                    {"id": "KB001", "title": "Billing FAQ", "relevance": 0.95},
                    {"id": "KB002", "title": "Account Management", "relevance": 0.87}
                ]
            }
        elif ability_name == "solution_evaluation":
            return {
                "solutions": [
                    {"solution_id": "SOL001", "score": 92, "confidence": 0.88},
                    {"solution_id": "SOL002", "score": 76, "confidence": 0.72}
                ]
            }
        elif ability_name == "escalation_decision":
            return {
                "escalate": False,
                "reason": "Solution score above threshold",
                "assigned_agent": None
            }
        elif ability_name == "update_ticket":
            return {
                "status": "resolved",
                "resolution_time": "2025-01-16T11:45:00Z",
                "updated_fields": ["status", "resolution", "closed_date"]
            }
        elif ability_name == "close_ticket":
            return {
                "closed": True,
                "closure_code": "resolved_successfully",
                "closed_at": "2025-01-16T11:45:00Z"
            }
        elif ability_name == "response_generation":
            return {
                "response": "Thank you for contacting us. Your billing inquiry has been resolved. Your account is in good standing.",
                "tone": "professional",
                "language": "english"
            }
        elif ability_name == "execute_api_calls":
            return {
                "crm_updated": True,
                "order_system_notified": True,
                "api_calls": ["UPDATE_CRM", "NOTIFY_ORDER_SYSTEM"]
            }
        elif ability_name == "trigger_notifications":
            return {
                "email_sent": True,
                "sms_sent": False,
                "notification_id": "NOTIF_12345"
            }
        else:
            return {"status": "ability_not_found", "ability": ability_name}

class LangGraphStage:
    """Represents a stage in the Lang Graph workflow"""
    
    def __init__(self, stage_name: str, stage_number: int, mode: StageMode, abilities: List[Ability], user_prompt: str = ""):
        self.stage_name = stage_name
        self.stage_number = stage_number
        self.mode = mode
        self.abilities = abilities
        self.user_prompt = user_prompt
        
        # Initialize MCP clients for different server types
        self.mcp_clients = {
            MCPServerType.COMMON: MCPClient(MCPServerType.COMMON),
            MCPServerType.ATLAS: MCPClient(MCPServerType.ATLAS)
        }
    
    async def execute(self, state: CustomerSupportState) -> CustomerSupportState:
        """Execute the stage based on its mode"""
        logger.info(f"Executing Stage {self.stage_number}: {self.stage_name} ({self.mode.value})")
        
        # Update current stage in state
        state.current_stage = self.stage_name
        state.stage_history.append(self.stage_name)
        
        execution_entry = {
            "stage": self.stage_name,
            "mode": self.mode.value,
            "timestamp": datetime.now().isoformat(),
            "abilities_executed": []
        }
        
        if self.mode == StageMode.DETERMINISTIC:
            # Execute abilities in sequence
            for ability in self.abilities:
                result = await self._execute_ability(ability, state)
                execution_entry["abilities_executed"].append({
                    "ability": ability.name,
                    "server": ability.server_type.value,
                    "result": result
                })
                await self._update_state_with_result(ability.name, result, state)
                
        elif self.mode == StageMode.NON_DETERMINISTIC:
            # Execute abilities dynamically based on context/scoring
            logger.info(f"Non-deterministic execution: {self.user_prompt}")
            
            # For DECIDE stage, evaluate solutions first, then decide on escalation
            if self.stage_name == "DECIDE":
                # First execute solution_evaluation
                solution_ability = next((a for a in self.abilities if a.name == "solution_evaluation"), None)
                if solution_ability:
                    result = await self._execute_ability(solution_ability, state)
                    execution_entry["abilities_executed"].append({
                        "ability": solution_ability.name,
                        "server": solution_ability.server_type.value,
                        "result": result
                    })
                    await self._update_state_with_result(solution_ability.name, result, state)
                    
                    # Check if escalation is needed based on scores
                    max_score = max([sol["score"] for sol in result.get("solutions", [{"score": 0}])])
                    
                    if max_score < 90:  # Escalation threshold
                        escalation_ability = next((a for a in self.abilities if a.name == "escalation_decision"), None)
                        if escalation_ability:
                            escalation_result = await self._execute_ability(escalation_ability, state)
                            execution_entry["abilities_executed"].append({
                                "ability": escalation_ability.name,
                                "server": escalation_ability.server_type.value,
                                "result": escalation_result
                            })
                            await self._update_state_with_result(escalation_ability.name, escalation_result, state)
                    
                    # Always update payload
                    update_ability = next((a for a in self.abilities if a.name == "update_payload"), None)
                    if update_ability:
                        update_result = {"payload_updated": True, "decision_recorded": True}
                        execution_entry["abilities_executed"].append({
                            "ability": update_ability.name,
                            "server": "STATE",
                            "result": update_result
                        })
                        
        elif self.mode == StageMode.HUMAN:
            # Human interaction required
            for ability in self.abilities:
                result = await self._execute_ability(ability, state)
                execution_entry["abilities_executed"].append({
                    "ability": ability.name,
                    "server": ability.server_type.value,
                    "result": result
                })
                await self._update_state_with_result(ability.name, result, state)
        
        state.execution_log.append(execution_entry)
        logger.info(f"Completed Stage {self.stage_number}: {self.stage_name}")
        return state
    
    async def _execute_ability(self, ability: Ability, state: CustomerSupportState) -> Dict[str, Any]:
        """Execute a specific ability via appropriate MCP client"""
        client = self.mcp_clients[ability.server_type]
        payload = asdict(state)
        return await client.execute_ability(ability.name, payload)
    
    async def _update_state_with_result(self, ability_name: str, result: Dict[str, Any], state: CustomerSupportState):
        """Update state with ability execution result"""
        if ability_name == "parse_request_text":
            state.parsed_request = result
        elif ability_name == "extract_entities":
            state.extracted_entities = result
        elif ability_name == "normalize_fields":
            state.normalized_fields = result
        elif ability_name == "enrich_records":
            state.enriched_records = result
        elif ability_name == "add_flags_calculations":
            state.flags_calculations = result
        elif ability_name == "extract_answer":
            state.clarification_response = result.get("customer_response", "")
        elif ability_name == "knowledge_base_search":
            state.knowledge_base_results = result.get("articles", [])
        elif ability_name == "solution_evaluation":
            state.solution_scores = result.get("solutions", [])
        elif ability_name == "escalation_decision":
            state.escalation_decision = result
        elif ability_name == "update_ticket" or ability_name == "close_ticket":
            state.ticket_updates.update(result)
        elif ability_name == "response_generation":
            state.generated_response = result.get("response", "")
        elif ability_name == "execute_api_calls":
            state.api_call_results.append(result)
        elif ability_name == "trigger_notifications":
            state.notification_results = result

class LangGraphAgent:
    """Main Lang Graph Agent - Langie"""
    
    def __init__(self):
        self.stages = self._initialize_stages()
        logger.info("Langie - Lang Graph Agent initialized with 11 stages")
    
    def _initialize_stages(self) -> List[LangGraphStage]:
        """Initialize all 11 stages with their abilities"""
        stages = []
        
        # Stage 1: INTAKE
        stages.append(LangGraphStage(
            "INTAKE", 1, StageMode.DETERMINISTIC,
            [Ability("accept_payload", "Capture incoming request payload", MCPServerType.COMMON)],
            "Accept and validate incoming customer support payload"
        ))
        
        # Stage 2: UNDERSTAND
        stages.append(LangGraphStage(
            "UNDERSTAND", 2, StageMode.DETERMINISTIC,
            [
                Ability("parse_request_text", "Convert unstructured request to structured data", MCPServerType.COMMON),
                Ability("extract_entities", "Identify product, account, dates", MCPServerType.ATLAS)
            ],
            "Execute abilities in sequence to understand the request"
        ))
        
        # Stage 3: PREPARE
        stages.append(LangGraphStage(
            "PREPARE", 3, StageMode.DETERMINISTIC,
            [
                Ability("normalize_fields", "Standardize dates, codes, IDs", MCPServerType.COMMON),
                Ability("enrich_records", "Add SLA, historical ticket info", MCPServerType.ATLAS),
                Ability("add_flags_calculations", "Compute priority or SLA risk", MCPServerType.COMMON)
            ],
            "Execute abilities in sequence to prepare data for processing"
        ))
        
        # Stage 4: ASK
        stages.append(LangGraphStage(
            "ASK", 4, StageMode.HUMAN,
            [Ability("clarify_question", "Request missing information", MCPServerType.ATLAS)],
            "Ask clarifying questions if needed"
        ))
        
        # Stage 5: WAIT
        stages.append(LangGraphStage(
            "WAIT", 5, StageMode.DETERMINISTIC,
            [
                Ability("extract_answer", "Wait and capture concise response", MCPServerType.ATLAS),
                Ability("store_answer", "Update payload with response", MCPServerType.COMMON)
            ],
            "Execute abilities in sequence to capture customer response"
        ))
        
        # Stage 6: RETRIEVE
        stages.append(LangGraphStage(
            "RETRIEVE", 6, StageMode.DETERMINISTIC,
            [
                Ability("knowledge_base_search", "Lookup KB or FAQ", MCPServerType.ATLAS),
                Ability("store_data", "Attach retrieved info to payload", MCPServerType.COMMON)
            ],
            "Execute abilities in sequence to retrieve relevant information"
        ))
        
        # Stage 7: DECIDE
        stages.append(LangGraphStage(
            "DECIDE", 7, StageMode.NON_DETERMINISTIC,
            [
                Ability("solution_evaluation", "Score potential solutions 1-100", MCPServerType.COMMON),
                Ability("escalation_decision", "Assign to human agent if score <90", MCPServerType.ATLAS),
                Ability("update_payload", "Record decision outcomes", MCPServerType.COMMON)
            ],
            "Score solutions and escalate if <90"
        ))
        
        # Stage 8: UPDATE
        stages.append(LangGraphStage(
            "UPDATE", 8, StageMode.DETERMINISTIC,
            [
                Ability("update_ticket", "Modify status, fields, priority", MCPServerType.ATLAS),
                Ability("close_ticket", "Mark issue resolved", MCPServerType.ATLAS)
            ],
            "Execute abilities in sequence to update ticket status"
        ))
        
        # Stage 9: CREATE
        stages.append(LangGraphStage(
            "CREATE", 9, StageMode.DETERMINISTIC,
            [Ability("response_generation", "Draft customer reply", MCPServerType.COMMON)],
            "Execute ability to generate customer response"
        ))
        
        # Stage 10: DO
        stages.append(LangGraphStage(
            "DO", 10, StageMode.DETERMINISTIC,
            [
                Ability("execute_api_calls", "Trigger CRM/order system actions", MCPServerType.ATLAS),
                Ability("trigger_notifications", "Notify customer", MCPServerType.ATLAS)
            ],
            "Execute abilities in sequence to perform external actions"
        ))
        
        # Stage 11: COMPLETE
        stages.append(LangGraphStage(
            "COMPLETE", 11, StageMode.DETERMINISTIC,
            [Ability("output_payload", "Print final structured payload", MCPServerType.COMMON)],
            "Output final structured payload"
        ))
        
        return stages
    
    async def execute_workflow(self, input_payload: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the complete customer support workflow"""
        logger.info("Starting customer support workflow execution")
        logger.info(f"Input payload: {json.dumps(input_payload, indent=2)}")
        
        # Initialize state with input payload
        state = CustomerSupportState(
            customer_name=input_payload.get("customer_name", ""),
            email=input_payload.get("email", ""),
            query=input_payload.get("query", ""),
            priority=input_payload.get("priority", ""),
            ticket_id=input_payload.get("ticket_id", "")
        )
        
        # Execute all 11 stages
        for stage in self.stages:
            state = await stage.execute(state)
            
            # Special handling for COMPLETE stage
            if stage.stage_name == "COMPLETE":
                state.final_payload = {
                    "ticket_id": state.ticket_id,
                    "customer_name": state.customer_name,
                    "email": state.email,
                    "query": state.query,
                    "priority": state.priority,
                    "resolution": state.generated_response,
                    "status": "completed",
                    "stage_history": state.stage_history,
                    "parsed_request": state.parsed_request,
                    "entities": state.extracted_entities,
                    "enrichment": state.enriched_records,
                    "knowledge_base": state.knowledge_base_results,
                    "solution_scores": state.solution_scores,
                    "escalation": state.escalation_decision,
                    "notifications": state.notification_results,
                    "completion_time": datetime.now().isoformat()
                }
        
        logger.info("Workflow execution completed successfully")
        return {
            "final_payload": state.final_payload,
            "execution_log": state.execution_log,
            "stage_history": state.stage_history
        }
    
    def get_agent_config(self) -> Dict[str, Any]:
        """Generate agent configuration"""
        config = {
            "agent_name": "Langie",
            "agent_type": "Lang Graph Customer Support Agent",
            "version": "1.0.0",
            "description": "Structured and logical Lang Graph Agent for customer support workflows",
            "input_schema": {
                "customer_name": "string",
                "email": "string",
                "query": "string", 
                "priority": "string",
                "ticket_id": "string"
            },
            "stages": [],
            "mcp_server_mapping": {
                "COMMON": "Abilities with no external data",
                "ATLAS": "Abilities requiring external system interaction"
            }
        }
        
        for stage in self.stages:
            stage_config = {
                "stage_number": stage.stage_number,
                "stage_name": stage.stage_name,
                "mode": stage.mode.value,
                "user_prompt": stage.user_prompt,
                "abilities": []
            }
            
            for ability in stage.abilities:
                stage_config["abilities"].append({
                    "name": ability.name,
                    "description": ability.description,
                    "mcp_server": ability.server_type.value
                })
            
            config["stages"].append(stage_config)
        
        return config

# Demo execution function
async def demo_run():
    """Demo run with sample customer query"""
    
    # Sample input payload
    sample_input = {
        "customer_name": "John Doe",
        "email": "john.doe@example.com", 
        "query": "I have a billing issue with my premium subscription. It charged me twice this month.",
        "priority": "medium",
        "ticket_id": "TKT_001_2025"
    }
    
    # Initialize agent
    agent = LangGraphAgent()
    
    # Get agent configuration
    config = agent.get_agent_config()
    print("=== AGENT CONFIGURATION ===")
    print(json.dumps(config, indent=2))
    print("\n")
    
    # Execute workflow
    print("=== WORKFLOW EXECUTION ===")
    result = await agent.execute_workflow(sample_input)
    
    print("\n=== FINAL RESULTS ===")
    print(json.dumps(result, indent=2))
    
    return result

# For Jupyter notebook compatibility - use await instead of asyncio.run()
async def run_demo_jupyter():
    """Jupyter-compatible demo runner"""
    return await demo_run()

if __name__ == "__main__":
    # Run the demo
    asyncio.run(demo_run())
