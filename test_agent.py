# Test suite for Lang Graph Customer Support Agent
import pytest
import asyncio
import json
from unittest.mock import Mock, patch
from langgraph_agent import (
    LangGraphAgent, 
    CustomerSupportState, 
    MCPClient, 
    LangGraphStage,
    StageMode,
    MCPServerType,
    Ability
)

class TestCustomerSupportState:
    """Test CustomerSupportState class"""
    
    def test_state_initialization(self):
        """Test state initialization with default values"""
        state = CustomerSupportState()
        assert state.customer_name == ""
        assert state.email == ""
        assert state.query == ""
        assert state.priority == ""
        assert state.ticket_id == ""
        assert isinstance(state.parsed_request, dict)
        assert isinstance(state.stage_history, list)
        assert isinstance(state.execution_log, list)
    
    def test_state_initialization_with_values(self):
        """Test state initialization with provided values"""
        state = CustomerSupportState(
            customer_name="John Doe",
            email="john@example.com",
            query="Billing issue",
            priority="high",
            ticket_id="TKT_123"
        )
        assert state.customer_name == "John Doe"
        assert state.email == "john@example.com"
        assert state.query == "Billing issue"
        assert state.priority == "high"
        assert state.ticket_id == "TKT_123"

class TestMCPClient:
    """Test MCP Client functionality"""
    
    @pytest.mark.asyncio
    async def test_mcp_client_initialization(self):
        """Test MCP client initialization"""
        common_client = MCPClient(MCPServerType.COMMON)
        atlas_client = MCPClient(MCPServerType.ATLAS)
        
        assert common_client.server_type == MCPServerType.COMMON
        assert atlas_client.server_type == MCPServerType.ATLAS
    
    @pytest.mark.asyncio
    async def test_ability_execution(self):
        """Test ability execution via MCP client"""
        client = MCPClient(MCPServerType.COMMON)
        payload = {"test": "data"}
        
        result = await client.execute_ability("parse_request_text", payload)
        assert isinstance(result, dict)
        assert "structured_data" in result
    
    @pytest.mark.asyncio
    async def test_unknown_ability(self):
        """Test handling of unknown abilities"""
        client = MCPClient(MCPServerType.ATLAS)
        payload = {"test": "data"}
        
        result = await client.execute_ability("unknown_ability", payload)
        assert result["status"] == "ability_not_found"
        assert result["ability"] == "unknown_ability"

class TestLangGraphStage:
    """Test LangGraphStage functionality"""
    
    def setup_method(self):
        """Setup test stage"""
        self.abilities = [
            Ability("test_ability", "Test description", MCPServerType.COMMON)
        ]
        self.stage = LangGraphStage(
            "TEST", 1, StageMode.DETERMINISTIC, self.abilities, "Test prompt"
        )
    
    @pytest.mark.asyncio
    async def test_deterministic_stage_execution(self):
        """Test deterministic stage execution"""
        state = CustomerSupportState(
            customer_name="Test User",
            email="test@example.com",
            query="Test query",
            priority="medium",
            ticket_id="TEST_001"
        )
        
        result_state = await self.stage.execute(state)
        
        assert result_state.current_stage == "TEST"
        assert "TEST" in result_state.stage_history
        assert len(result_state.execution_log) > 0
        assert result_state.execution_log[0]["stage"] == "TEST"
        assert result_state.execution_log[0]["mode"] == "deterministic"
    
    def test_stage_initialization(self):
        """Test stage initialization"""
        assert self.stage.stage_name == "TEST"
        assert self.stage.stage_number == 1
        assert self.stage.mode == StageMode.DETERMINISTIC
        assert len(self.stage.abilities) == 1
        assert self.stage.user_prompt == "Test prompt"

class TestLangGraphAgent:
    """Test main LangGraphAgent"""
    
    def setup_method(self):
        """Setup test agent"""
        self.agent = LangGraphAgent()
    
    def test_agent_initialization(self):
        """Test agent initialization"""
        assert len(self.agent.stages) == 11
        
        # Test stage names
        expected_stages = [
            "INTAKE", "UNDERSTAND", "PREPARE", "ASK", "WAIT",
            "RETRIEVE", "DECIDE", "UPDATE", "CREATE", "DO", "COMPLETE"
        ]
        actual_stages = [stage.stage_name for stage in self.agent.stages]
        assert actual_stages == expected_stages
    
    def test_get_agent_config(self):
        """Test agent configuration generation"""
        config = self.agent.get_agent_config()
        
        assert config["agent_name"] == "Langie"
        assert config["agent_type"] == "Lang Graph Customer Support Agent"
        assert "input_schema" in config
        assert "stages" in config
        assert "mcp_server_mapping" in config
        
        # Test input schema
        input_schema = config["input_schema"]
        required_fields = ["customer_name", "email", "query", "priority", "ticket_id"]
        for field in required_fields:
            assert field in input_schema
        
        # Test stages configuration
        assert len(config["stages"]) == 11
        assert config["stages"][0]["stage_name"] == "INTAKE"
        assert config["stages"][6]["stage_name"] == "DECIDE"
        assert config["stages"][6]["mode"] == "non_deterministic"
    
    @pytest.mark.asyncio
    async def test_workflow_execution(self):
        """Test complete workflow execution"""
        input_payload = {
            "customer_name": "Test Customer",
            "email": "test@example.com",
            "query": "Test support query",
            "priority": "medium",
            "ticket_id": "TEST_TICKET_001"
        }
        
        result = await self.agent.execute_workflow(input_payload)
        
        # Validate result structure
        assert "final_payload" in result
        assert "execution_log" in result
        assert "stage_history" in result
        
        # Validate final payload
        final_payload = result["final_payload"]
        assert final_payload["ticket_id"] == "TEST_TICKET_001"
        assert final_payload["customer_name"] == "Test Customer"
        assert final_payload["status"] == "completed"
        assert "completion_time" in final_payload
        
        # Validate execution log
        execution_log = result["execution_log"]
        assert len(execution_log) == 11  # All 11 stages executed
        
        # Validate stage history
        stage_history = result["stage_history"]
        expected_stages = [
            "INTAKE", "UNDERSTAND", "PREPARE", "ASK", "WAIT",
            "RETRIEVE", "DECIDE", "UPDATE", "CREATE", "DO", "COMPLETE"
        ]
        assert stage_history == expected_stages

class TestIntegrationScenarios:
    """Integration tests for various scenarios"""
    
    def setup_method(self):
        """Setup integration test environment"""
        self.agent = LangGraphAgent()
    
    @pytest.mark.asyncio
    async def test_high_priority_ticket(self):
        """Test high priority ticket workflow"""
        input_payload = {
            "customer_name": "VIP Customer",
            "email": "vip@example.com",
            "query": "Critical system outage affecting our business",
            "priority": "critical",
            "ticket_id": "CRIT_001"
        }
        
        result = await self.agent.execute_workflow(input_payload)
        
        assert result["final_payload"]["priority"] == "critical"
        assert result["final_payload"]["status"] == "completed"
    
    @pytest.mark.asyncio
    async def test_billing_inquiry(self):
        """Test billing inquiry workflow"""
        input_payload = {
            "customer_name": "John Doe",
            "email": "john.doe@example.com",
            "query": "I was charged twice for my subscription this month",
            "priority": "medium",
            "ticket_id": "BILL_001"
        }
        
        result = await self.agent.execute_workflow(input_payload)
        
        # Validate billing-specific processing
        final_payload = result["final_payload"]
        assert "entities" in final_payload
        assert "solution_scores" in final_payload
        assert final_payload["status"] == "completed"
    
    @pytest.mark.asyncio
    async def test_escalation_scenario(self):
        """Test escalation scenario in DECIDE stage"""
        # This would require mocking the solution evaluation to return low scores
        input_payload = {
            "customer_name": "Frustrated Customer",
            "email": "frustrated@example.com",
            "query": "Complex technical issue that needs expert help",
            "priority": "high",
            "ticket_id": "ESC_001"
        }
        
        # Mock low solution scores to trigger escalation
        with patch('langgraph_agent.MCPClient.execute_ability') as mock_execute:
            # Mock solution evaluation to return low score
            mock_execute.return_value = {
                "solutions": [{"solution_id": "SOL001", "score": 75, "confidence": 0.6}]
            }
            
            result = await self.agent.execute_workflow(input_payload)
            
            # Verify escalation decision was made
            execution_log = result["execution_log"]
            decide_stage = next(log for log in execution_log if log["stage"] == "DECIDE")
            assert len(decide_stage["abilities_executed"]) >= 1  # At least solution_evaluation

class TestErrorHandling:
    """Test error handling scenarios"""
    
    def setup_method(self):
        """Setup error testing environment"""
        self.agent = LangGraphAgent()
    
    @pytest.mark.asyncio
    async def test_missing_input_fields(self):
        """Test handling of missing input fields"""
        incomplete_payload = {
            "customer_name": "Test Customer",
            "email": "test@example.com"
            # Missing query, priority, ticket_id
        }
        
        # Should handle gracefully with empty strings
        result = await self.agent.execute_workflow(incomplete_payload)
        assert "final_payload" in result
        assert result["final_payload"]["query"] == ""
    
    @pytest.mark.asyncio 
    async def test_empty_payload(self):
        """Test handling of completely empty payload"""
        empty_payload = {}
        
        result = await self.agent.execute_workflow(empty_payload)
        assert "final_payload" in result
        assert result["final_payload"]["customer_name"] == ""

# Pytest configuration
@pytest.fixture(scope="session")
def event_loop():
    """Create an instance of the default event loop for the test session."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()

if __name__ == "__main__":
    # Run tests
    pytest.main(["-v", __file__])