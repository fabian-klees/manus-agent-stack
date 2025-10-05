-- Manus Agent Stack Database Schema
-- Supabase PostgreSQL Schema

-- Enable necessary extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- Companies table
CREATE TABLE companies (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL,
    industry VARCHAR(100),
    description TEXT,
    website VARCHAR(255),
    size_category VARCHAR(50), -- startup, small, medium, large, enterprise
    founded_year INTEGER,
    headquarters VARCHAR(255),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Analysis sessions table
CREATE TABLE analysis_sessions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    company_id UUID REFERENCES companies(id) ON DELETE CASCADE,
    session_name VARCHAR(255),
    status VARCHAR(50) DEFAULT 'pending', -- pending, processing, completed, error
    started_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    completed_at TIMESTAMP WITH TIME ZONE,
    total_progress INTEGER DEFAULT 0,
    dossier_pages INTEGER DEFAULT 0,
    ideas_generated INTEGER DEFAULT 0,
    created_by UUID, -- User ID from Supabase Auth
    metadata JSONB DEFAULT '{}'::jsonb
);

-- Agent executions table
CREATE TABLE agent_executions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    session_id UUID REFERENCES analysis_sessions(id) ON DELETE CASCADE,
    agent_type VARCHAR(100) NOT NULL, -- market, finance, legal, etc.
    agent_name VARCHAR(255) NOT NULL,
    status VARCHAR(50) DEFAULT 'pending', -- pending, processing, completed, error
    progress INTEGER DEFAULT 0,
    started_at TIMESTAMP WITH TIME ZONE,
    completed_at TIMESTAMP WITH TIME ZONE,
    execution_time_seconds INTEGER,
    input_data JSONB,
    output_data JSONB,
    error_message TEXT,
    confidence_score DECIMAL(3,2),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Market analysis results table
CREATE TABLE market_analysis (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    execution_id UUID REFERENCES agent_executions(id) ON DELETE CASCADE,
    tam_billion_usd DECIMAL(10,2),
    sam_billion_usd DECIMAL(10,2),
    som_billion_usd DECIMAL(10,2),
    market_growth_rate DECIMAL(5,2),
    competitive_intensity DECIMAL(3,2),
    porters_forces JSONB,
    swot_analysis JSONB,
    market_trends JSONB,
    recommendations JSONB,
    evidence_sources JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Financial models table
CREATE TABLE financial_models (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    execution_id UUID REFERENCES agent_executions(id) ON DELETE CASCADE,
    model_version VARCHAR(50),
    projection_years INTEGER DEFAULT 5,
    currency VARCHAR(3) DEFAULT 'USD',
    income_statement JSONB,
    balance_sheet JSONB,
    cash_flow_statement JSONB,
    financial_ratios JSONB,
    dcf_valuation JSONB,
    scenario_analysis JSONB,
    break_even_analysis JSONB,
    assumptions JSONB,
    validation_results JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Legal due diligence table
CREATE TABLE legal_due_diligence (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    execution_id UUID REFERENCES agent_executions(id) ON DELETE CASCADE,
    ip_analysis JSONB,
    hr_compliance JSONB,
    data_protection JSONB,
    contract_analysis JSONB,
    risk_profile JSONB,
    red_flags JSONB,
    compliance_checklist JSONB,
    legal_recommendations JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- ESG assessments table
CREATE TABLE esg_assessments (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    execution_id UUID REFERENCES agent_executions(id) ON DELETE CASCADE,
    esg_score DECIMAL(5,2),
    environmental_score DECIMAL(5,2),
    social_score DECIMAL(5,2),
    governance_score DECIMAL(5,2),
    sdg_mapping JSONB,
    maslow_mapping JSONB,
    impact_assessment JSONB,
    materiality_analysis JSONB,
    sustainability_metrics JSONB,
    esg_recommendations JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Source verifications table
CREATE TABLE source_verifications (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    execution_id UUID REFERENCES agent_executions(id) ON DELETE CASCADE,
    total_sources INTEGER,
    verified_sources INTEGER,
    verification_rate DECIMAL(5,2),
    trust_score DECIMAL(3,2),
    source_quality JSONB,
    citation_analysis JSONB,
    verification_summary JSONB,
    failed_verifications JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- UI optimizations table
CREATE TABLE ui_optimizations (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    execution_id UUID REFERENCES agent_executions(id) ON DELETE CASCADE,
    usage_analytics JSONB,
    funnel_analysis JSONB,
    ux_assessment JSONB,
    optimization_hypotheses JSONB,
    ab_test_plans JSONB,
    ui_improvements JSONB,
    ice_scores JSONB,
    implementation_roadmap JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Business ideas table
CREATE TABLE business_ideas (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    execution_id UUID REFERENCES agent_executions(id) ON DELETE CASCADE,
    idea_title VARCHAR(255),
    category VARCHAR(100),
    description TEXT,
    maslow_level VARCHAR(50),
    sdgs INTEGER[],
    market_potential_usd BIGINT,
    global_reach_percent INTEGER,
    implementation_complexity VARCHAR(20),
    time_to_market_months INTEGER,
    funding_required_usd INTEGER,
    next_steps JSONB,
    idea_score DECIMAL(3,2),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Dossiers table
CREATE TABLE dossiers (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    session_id UUID REFERENCES analysis_sessions(id) ON DELETE CASCADE,
    title VARCHAR(255),
    total_pages INTEGER DEFAULT 260,
    sections JSONB,
    table_of_contents JSONB,
    executive_summary JSONB,
    appendices JSONB,
    bibliography JSONB,
    quality_metrics JSONB,
    export_formats VARCHAR[],
    file_path VARCHAR(500),
    generated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- User preferences table
CREATE TABLE user_preferences (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL, -- Supabase Auth user ID
    preferences JSONB DEFAULT '{}'::jsonb,
    notification_settings JSONB DEFAULT '{}'::jsonb,
    dashboard_layout JSONB DEFAULT '{}'::jsonb,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- API usage tracking
CREATE TABLE api_usage (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID,
    session_id UUID REFERENCES analysis_sessions(id),
    endpoint VARCHAR(255),
    method VARCHAR(10),
    status_code INTEGER,
    response_time_ms INTEGER,
    request_size_bytes INTEGER,
    response_size_bytes INTEGER,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes for performance
CREATE INDEX idx_analysis_sessions_company_id ON analysis_sessions(company_id);
CREATE INDEX idx_analysis_sessions_status ON analysis_sessions(status);
CREATE INDEX idx_analysis_sessions_created_by ON analysis_sessions(created_by);
CREATE INDEX idx_agent_executions_session_id ON agent_executions(session_id);
CREATE INDEX idx_agent_executions_agent_type ON agent_executions(agent_type);
CREATE INDEX idx_agent_executions_status ON agent_executions(status);
CREATE INDEX idx_business_ideas_execution_id ON business_ideas(execution_id);
CREATE INDEX idx_business_ideas_category ON business_ideas(category);
CREATE INDEX idx_business_ideas_score ON business_ideas(idea_score DESC);
CREATE INDEX idx_api_usage_user_id ON api_usage(user_id);
CREATE INDEX idx_api_usage_created_at ON api_usage(created_at);

-- Row Level Security (RLS) policies
ALTER TABLE companies ENABLE ROW LEVEL SECURITY;
ALTER TABLE analysis_sessions ENABLE ROW LEVEL SECURITY;
ALTER TABLE agent_executions ENABLE ROW LEVEL SECURITY;
ALTER TABLE user_preferences ENABLE ROW LEVEL SECURITY;

-- RLS Policies
CREATE POLICY "Users can view their own analysis sessions" ON analysis_sessions
    FOR SELECT USING (auth.uid() = created_by);

CREATE POLICY "Users can create analysis sessions" ON analysis_sessions
    FOR INSERT WITH CHECK (auth.uid() = created_by);

CREATE POLICY "Users can update their own analysis sessions" ON analysis_sessions
    FOR UPDATE USING (auth.uid() = created_by);

CREATE POLICY "Users can view their own preferences" ON user_preferences
    FOR ALL USING (auth.uid() = user_id);

-- Functions for automatic timestamp updates
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Triggers for automatic timestamp updates
CREATE TRIGGER update_companies_updated_at BEFORE UPDATE ON companies
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_user_preferences_updated_at BEFORE UPDATE ON user_preferences
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Function to calculate session progress
CREATE OR REPLACE FUNCTION calculate_session_progress(session_uuid UUID)
RETURNS INTEGER AS $$
DECLARE
    total_agents INTEGER;
    completed_agents INTEGER;
    progress INTEGER;
BEGIN
    SELECT COUNT(*) INTO total_agents 
    FROM agent_executions 
    WHERE session_id = session_uuid;
    
    SELECT COUNT(*) INTO completed_agents 
    FROM agent_executions 
    WHERE session_id = session_uuid AND status = 'completed';
    
    IF total_agents = 0 THEN
        RETURN 0;
    END IF;
    
    progress := (completed_agents * 100) / total_agents;
    
    UPDATE analysis_sessions 
    SET total_progress = progress 
    WHERE id = session_uuid;
    
    RETURN progress;
END;
$$ LANGUAGE plpgsql;

-- Function to generate daily idea statistics
CREATE OR REPLACE FUNCTION get_daily_idea_stats(target_date DATE DEFAULT CURRENT_DATE)
RETURNS TABLE (
    total_ideas BIGINT,
    avg_score DECIMAL,
    top_category VARCHAR,
    ideas_by_maslow JSONB
) AS $$
BEGIN
    RETURN QUERY
    SELECT 
        COUNT(*) as total_ideas,
        AVG(idea_score) as avg_score,
        (SELECT category FROM business_ideas 
         WHERE DATE(created_at) = target_date 
         GROUP BY category 
         ORDER BY COUNT(*) DESC 
         LIMIT 1) as top_category,
        (SELECT jsonb_object_agg(maslow_level, cnt)
         FROM (
             SELECT maslow_level, COUNT(*) as cnt
             FROM business_ideas 
             WHERE DATE(created_at) = target_date
             GROUP BY maslow_level
         ) sub) as ideas_by_maslow
    FROM business_ideas 
    WHERE DATE(created_at) = target_date;
END;
$$ LANGUAGE plpgsql;

-- Sample data for testing
INSERT INTO companies (name, industry, description, size_category) VALUES
('TechCorp Inc.', 'Technology', 'Innovative software solutions', 'medium'),
('GreenEnergy Ltd.', 'Renewable Energy', 'Sustainable energy solutions', 'startup'),
('HealthTech Solutions', 'Healthcare', 'Digital health platforms', 'small');

COMMENT ON TABLE companies IS 'Stores company information for analysis';
COMMENT ON TABLE analysis_sessions IS 'Tracks analysis sessions and their progress';
COMMENT ON TABLE agent_executions IS 'Records individual agent execution details';
COMMENT ON TABLE business_ideas IS 'Stores generated business ideas with scoring';
COMMENT ON TABLE dossiers IS 'Contains compiled analysis dossiers';
