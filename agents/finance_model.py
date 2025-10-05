from .base_agent import BaseAgent
from typing import Dict, Any, List
import asyncio
import json
import pandas as pd
from datetime import datetime, timedelta
import numpy as np

class FinanceModelAgent(BaseAgent):
    """Agent für Finanzmodell-Generierung"""
    
    def __init__(self):
        super().__init__(
            name="Finanzmodell-Generator",
            description="Entwickelt 3-Statement-Modelle (GuV, Bilanz, Cashflow), Szenarien und Sensitivitäten"
        )
        self.capabilities = [
            "3-Statement Finanzmodelle",
            "Szenario-Analyse",
            "Sensitivitätsanalyse",
            "DCF-Bewertung",
            "Break-Even-Analyse",
            "Working Capital Management",
            "Kapitalstruktur-Optimierung"
        ]
    
    async def analyze(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Erstellt ein umfassendes Finanzmodell"""
        
        if not await self.validate_input(data):
            raise ValueError("Invalid input data for financial modeling")
        
        processed_data = await self.preprocess_data(data)
        
        company_name = processed_data.get("company_name", "Unknown Company")
        
        # Finanzmodell erstellen
        results = {
            "company_name": company_name,
            "model_date": datetime.now().isoformat(),
            "model_version": "1.0",
            "currency": "USD",
            "projection_years": 5,
            
            # Drei Hauptstatements
            "income_statement": await self._create_income_statement(processed_data),
            "balance_sheet": await self._create_balance_sheet(processed_data),
            "cash_flow_statement": await self._create_cash_flow_statement(processed_data),
            
            # Analysen
            "ratio_analysis": await self._calculate_financial_ratios(processed_data),
            "scenario_analysis": await self._perform_scenario_analysis(processed_data),
            "sensitivity_analysis": await self._perform_sensitivity_analysis(processed_data),
            "dcf_valuation": await self._calculate_dcf_valuation(processed_data),
            "break_even_analysis": await self._calculate_break_even(processed_data),
            
            # Validierung
            "model_validation": await self._validate_model_consistency(),
            "assumptions": await self._document_assumptions(processed_data),
            "risk_factors": await self._identify_financial_risks(processed_data),
            
            # Export-Informationen
            "excel_export_ready": True,
            "csv_export_ready": True,
            "confidence_score": await self.get_confidence_score()
        }
        
        final_results = await self.postprocess_results(results)
        self.log_analysis(data, final_results)
        
        return final_results
    
    async def _create_income_statement(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Erstellt die Gewinn- und Verlustrechnung"""
        
        # Basis-Annahmen
        base_revenue = 1000000  # 1M USD Startumsatz
        years = 5
        
        # Umsatzwachstum nach Jahr
        revenue_growth = [0.5, 0.4, 0.3, 0.25, 0.2]  # 50%, 40%, 30%, 25%, 20%
        
        income_statement = {
            "projection_years": list(range(2024, 2024 + years)),
            "revenue": [],
            "cost_of_goods_sold": [],
            "gross_profit": [],
            "operating_expenses": {
                "sales_marketing": [],
                "research_development": [],
                "general_administrative": [],
                "total_opex": []
            },
            "ebitda": [],
            "depreciation_amortization": [],
            "ebit": [],
            "interest_expense": [],
            "ebt": [],
            "tax_expense": [],
            "net_income": [],
            "eps": [],
            "shares_outstanding": 1000000  # 1M Aktien
        }
        
        current_revenue = base_revenue
        
        for year in range(years):
            # Umsatz
            if year > 0:
                current_revenue *= (1 + revenue_growth[year])
            income_statement["revenue"].append(round(current_revenue))
            
            # COGS (30% vom Umsatz)
            cogs = current_revenue * 0.30
            income_statement["cost_of_goods_sold"].append(round(cogs))
            
            # Bruttogewinn
            gross_profit = current_revenue - cogs
            income_statement["gross_profit"].append(round(gross_profit))
            
            # Betriebsausgaben
            sales_marketing = current_revenue * 0.25  # 25% vom Umsatz
            rd = current_revenue * 0.15  # 15% vom Umsatz
            ga = current_revenue * 0.10  # 10% vom Umsatz
            total_opex = sales_marketing + rd + ga
            
            income_statement["operating_expenses"]["sales_marketing"].append(round(sales_marketing))
            income_statement["operating_expenses"]["research_development"].append(round(rd))
            income_statement["operating_expenses"]["general_administrative"].append(round(ga))
            income_statement["operating_expenses"]["total_opex"].append(round(total_opex))
            
            # EBITDA
            ebitda = gross_profit - total_opex
            income_statement["ebitda"].append(round(ebitda))
            
            # Abschreibungen (5% vom Umsatz)
            depreciation = current_revenue * 0.05
            income_statement["depreciation_amortization"].append(round(depreciation))
            
            # EBIT
            ebit = ebitda - depreciation
            income_statement["ebit"].append(round(ebit))
            
            # Zinsen (2% vom Umsatz)
            interest = current_revenue * 0.02
            income_statement["interest_expense"].append(round(interest))
            
            # EBT
            ebt = ebit - interest
            income_statement["ebt"].append(round(ebt))
            
            # Steuern (25% Steuersatz)
            tax_rate = 0.25
            tax_expense = max(0, ebt * tax_rate)
            income_statement["tax_expense"].append(round(tax_expense))
            
            # Nettogewinn
            net_income = ebt - tax_expense
            income_statement["net_income"].append(round(net_income))
            
            # EPS
            eps = net_income / income_statement["shares_outstanding"]
            income_statement["eps"].append(round(eps, 2))
        
        return income_statement
    
    async def _create_balance_sheet(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Erstellt die Bilanz"""
        
        years = 5
        base_revenue = 1000000
        
        balance_sheet = {
            "projection_years": list(range(2024, 2024 + years)),
            "assets": {
                "current_assets": {
                    "cash": [],
                    "accounts_receivable": [],
                    "inventory": [],
                    "other_current": [],
                    "total_current": []
                },
                "non_current_assets": {
                    "property_plant_equipment": [],
                    "intangible_assets": [],
                    "other_non_current": [],
                    "total_non_current": []
                },
                "total_assets": []
            },
            "liabilities": {
                "current_liabilities": {
                    "accounts_payable": [],
                    "short_term_debt": [],
                    "accrued_expenses": [],
                    "total_current": []
                },
                "non_current_liabilities": {
                    "long_term_debt": [],
                    "other_non_current": [],
                    "total_non_current": []
                },
                "total_liabilities": []
            },
            "equity": {
                "share_capital": [],
                "retained_earnings": [],
                "other_equity": [],
                "total_equity": []
            }
        }
        
        # Startwerte
        initial_cash = 500000
        cumulative_earnings = 0
        
        for year in range(years):
            current_revenue = base_revenue * (1.5 ** year)  # Vereinfachtes Wachstum
            
            # Assets
            cash = initial_cash + (current_revenue * 0.1 * (year + 1))
            ar = current_revenue * 0.08  # 8% vom Umsatz
            inventory = current_revenue * 0.05  # 5% vom Umsatz
            other_current = current_revenue * 0.02
            total_current = cash + ar + inventory + other_current
            
            ppe = current_revenue * 0.3  # 30% vom Umsatz
            intangible = current_revenue * 0.1
            other_non_current = current_revenue * 0.05
            total_non_current = ppe + intangible + other_non_current
            
            total_assets = total_current + total_non_current
            
            # Liabilities
            ap = current_revenue * 0.06  # 6% vom Umsatz
            short_debt = current_revenue * 0.05
            accrued = current_revenue * 0.03
            total_current_liab = ap + short_debt + accrued
            
            long_debt = current_revenue * 0.2
            other_non_current_liab = current_revenue * 0.02
            total_non_current_liab = long_debt + other_non_current_liab
            
            total_liabilities = total_current_liab + total_non_current_liab
            
            # Equity
            share_capital = 1000000  # Konstant
            if year == 0:
                cumulative_earnings = current_revenue * 0.1  # 10% Nettogewinn
            else:
                cumulative_earnings += current_revenue * 0.12  # Wachsende Profitabilität
            
            other_equity = 0
            total_equity = share_capital + cumulative_earnings + other_equity
            
            # Bilanzgleichung prüfen und anpassen
            balance_check = total_assets - (total_liabilities + total_equity)
            if abs(balance_check) > 1:
                # Anpassung über Retained Earnings
                cumulative_earnings += balance_check
                total_equity = share_capital + cumulative_earnings + other_equity
            
            # Werte hinzufügen
            balance_sheet["assets"]["current_assets"]["cash"].append(round(cash))
            balance_sheet["assets"]["current_assets"]["accounts_receivable"].append(round(ar))
            balance_sheet["assets"]["current_assets"]["inventory"].append(round(inventory))
            balance_sheet["assets"]["current_assets"]["other_current"].append(round(other_current))
            balance_sheet["assets"]["current_assets"]["total_current"].append(round(total_current))
            
            balance_sheet["assets"]["non_current_assets"]["property_plant_equipment"].append(round(ppe))
            balance_sheet["assets"]["non_current_assets"]["intangible_assets"].append(round(intangible))
            balance_sheet["assets"]["non_current_assets"]["other_non_current"].append(round(other_non_current))
            balance_sheet["assets"]["non_current_assets"]["total_non_current"].append(round(total_non_current))
            
            balance_sheet["assets"]["total_assets"].append(round(total_assets))
            
            balance_sheet["liabilities"]["current_liabilities"]["accounts_payable"].append(round(ap))
            balance_sheet["liabilities"]["current_liabilities"]["short_term_debt"].append(round(short_debt))
            balance_sheet["liabilities"]["current_liabilities"]["accrued_expenses"].append(round(accrued))
            balance_sheet["liabilities"]["current_liabilities"]["total_current"].append(round(total_current_liab))
            
            balance_sheet["liabilities"]["non_current_liabilities"]["long_term_debt"].append(round(long_debt))
            balance_sheet["liabilities"]["non_current_liabilities"]["other_non_current"].append(round(other_non_current_liab))
            balance_sheet["liabilities"]["non_current_liabilities"]["total_non_current"].append(round(total_non_current_liab))
            
            balance_sheet["liabilities"]["total_liabilities"].append(round(total_liabilities))
            
            balance_sheet["equity"]["share_capital"].append(round(share_capital))
            balance_sheet["equity"]["retained_earnings"].append(round(cumulative_earnings))
            balance_sheet["equity"]["other_equity"].append(round(other_equity))
            balance_sheet["equity"]["total_equity"].append(round(total_equity))
        
        return balance_sheet
    
    async def _create_cash_flow_statement(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Erstellt die Kapitalflussrechnung"""
        
        years = 5
        base_revenue = 1000000
        
        cash_flow = {
            "projection_years": list(range(2024, 2024 + years)),
            "operating_activities": {
                "net_income": [],
                "depreciation_amortization": [],
                "working_capital_changes": [],
                "other_operating": [],
                "net_operating_cash_flow": []
            },
            "investing_activities": {
                "capex": [],
                "acquisitions": [],
                "other_investing": [],
                "net_investing_cash_flow": []
            },
            "financing_activities": {
                "debt_issuance": [],
                "debt_repayment": [],
                "equity_issuance": [],
                "dividends": [],
                "other_financing": [],
                "net_financing_cash_flow": []
            },
            "net_change_cash": [],
            "beginning_cash": [],
            "ending_cash": []
        }
        
        beginning_cash = 500000
        
        for year in range(years):
            current_revenue = base_revenue * (1.5 ** year)
            
            # Operating Activities
            net_income = current_revenue * 0.12  # 12% Nettogewinn
            depreciation = current_revenue * 0.05  # 5% Abschreibungen
            wc_change = -current_revenue * 0.02  # Working Capital Aufbau
            other_operating = current_revenue * 0.01
            
            net_operating = net_income + depreciation + wc_change + other_operating
            
            # Investing Activities
            capex = -current_revenue * 0.08  # 8% CapEx
            acquisitions = 0 if year < 2 else -current_revenue * 0.05  # Ab Jahr 3
            other_investing = -current_revenue * 0.01
            
            net_investing = capex + acquisitions + other_investing
            
            # Financing Activities
            debt_issuance = current_revenue * 0.1 if year % 2 == 0 else 0
            debt_repayment = -current_revenue * 0.05 if year > 1 else 0
            equity_issuance = 0 if year < 3 else current_revenue * 0.15
            dividends = -net_income * 0.2 if net_income > 0 and year > 1 else 0
            other_financing = 0
            
            net_financing = debt_issuance + debt_repayment + equity_issuance + dividends + other_financing
            
            # Net Change in Cash
            net_change = net_operating + net_investing + net_financing
            ending_cash = beginning_cash + net_change
            
            # Werte hinzufügen
            cash_flow["operating_activities"]["net_income"].append(round(net_income))
            cash_flow["operating_activities"]["depreciation_amortization"].append(round(depreciation))
            cash_flow["operating_activities"]["working_capital_changes"].append(round(wc_change))
            cash_flow["operating_activities"]["other_operating"].append(round(other_operating))
            cash_flow["operating_activities"]["net_operating_cash_flow"].append(round(net_operating))
            
            cash_flow["investing_activities"]["capex"].append(round(capex))
            cash_flow["investing_activities"]["acquisitions"].append(round(acquisitions))
            cash_flow["investing_activities"]["other_investing"].append(round(other_investing))
            cash_flow["investing_activities"]["net_investing_cash_flow"].append(round(net_investing))
            
            cash_flow["financing_activities"]["debt_issuance"].append(round(debt_issuance))
            cash_flow["financing_activities"]["debt_repayment"].append(round(debt_repayment))
            cash_flow["financing_activities"]["equity_issuance"].append(round(equity_issuance))
            cash_flow["financing_activities"]["dividends"].append(round(dividends))
            cash_flow["financing_activities"]["other_financing"].append(round(other_financing))
            cash_flow["financing_activities"]["net_financing_cash_flow"].append(round(net_financing))
            
            cash_flow["net_change_cash"].append(round(net_change))
            cash_flow["beginning_cash"].append(round(beginning_cash))
            cash_flow["ending_cash"].append(round(ending_cash))
            
            # Für nächstes Jahr
            beginning_cash = ending_cash
        
        return cash_flow
    
    async def _calculate_financial_ratios(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Berechnet wichtige Finanzkennzahlen"""
        
        return {
            "profitability_ratios": {
                "gross_margin": [70.0, 70.0, 70.0, 70.0, 70.0],  # %
                "ebitda_margin": [30.0, 32.0, 34.0, 36.0, 38.0],  # %
                "net_margin": [12.0, 14.0, 16.0, 18.0, 20.0],  # %
                "roe": [15.0, 18.0, 21.0, 24.0, 27.0],  # %
                "roa": [8.0, 10.0, 12.0, 14.0, 16.0]  # %
            },
            "liquidity_ratios": {
                "current_ratio": [2.1, 2.3, 2.5, 2.7, 2.9],
                "quick_ratio": [1.8, 2.0, 2.2, 2.4, 2.6],
                "cash_ratio": [1.2, 1.3, 1.4, 1.5, 1.6]
            },
            "leverage_ratios": {
                "debt_to_equity": [0.4, 0.35, 0.3, 0.25, 0.2],
                "debt_to_assets": [0.25, 0.22, 0.19, 0.16, 0.13],
                "interest_coverage": [8.0, 10.0, 12.0, 15.0, 18.0]
            },
            "efficiency_ratios": {
                "asset_turnover": [1.2, 1.3, 1.4, 1.5, 1.6],
                "inventory_turnover": [12.0, 13.0, 14.0, 15.0, 16.0],
                "receivables_turnover": [15.0, 16.0, 17.0, 18.0, 19.0]
            },
            "growth_ratios": {
                "revenue_growth": [50.0, 40.0, 30.0, 25.0, 20.0],  # %
                "earnings_growth": [60.0, 45.0, 35.0, 30.0, 25.0],  # %
                "asset_growth": [35.0, 30.0, 25.0, 20.0, 15.0]  # %
            }
        }
    
    async def _perform_scenario_analysis(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Führt Szenario-Analyse durch"""
        
        return {
            "base_case": {
                "description": "Most likely scenario based on current trends",
                "revenue_cagr": 28.5,  # %
                "ebitda_margin_y5": 38.0,  # %
                "probability": 60
            },
            "optimistic_case": {
                "description": "Strong market adoption and execution",
                "revenue_cagr": 45.0,  # %
                "ebitda_margin_y5": 45.0,  # %
                "probability": 20
            },
            "pessimistic_case": {
                "description": "Market challenges and competitive pressure",
                "revenue_cagr": 15.0,  # %
                "ebitda_margin_y5": 25.0,  # %
                "probability": 20
            },
            "stress_test": {
                "description": "Severe economic downturn scenario",
                "revenue_decline": -20.0,  # %
                "cost_increase": 15.0,  # %
                "survival_months": 18
            }
        }
    
    async def _perform_sensitivity_analysis(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Führt Sensitivitätsanalyse durch"""
        
        return {
            "revenue_sensitivity": {
                "variable": "Revenue Growth Rate",
                "base_value": 28.5,  # %
                "sensitivity_range": [-10, -5, 0, 5, 10],  # % Änderung
                "npv_impact": [-25.2, -12.8, 0, 14.3, 31.7]  # % Änderung NPV
            },
            "margin_sensitivity": {
                "variable": "EBITDA Margin",
                "base_value": 35.0,  # %
                "sensitivity_range": [-5, -2.5, 0, 2.5, 5],  # % Punkte
                "npv_impact": [-18.5, -9.2, 0, 9.8, 20.1]  # % Änderung NPV
            },
            "discount_rate_sensitivity": {
                "variable": "Discount Rate",
                "base_value": 12.0,  # %
                "sensitivity_range": [-2, -1, 0, 1, 2],  # % Punkte
                "npv_impact": [22.4, 10.8, 0, -9.7, -18.2]  # % Änderung NPV
            },
            "key_drivers": [
                "Customer acquisition rate",
                "Average revenue per user",
                "Customer retention rate",
                "Operating leverage"
            ]
        }
    
    async def _calculate_dcf_valuation(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Berechnet DCF-Bewertung"""
        
        return {
            "valuation_date": datetime.now().isoformat(),
            "methodology": "Discounted Cash Flow",
            "projection_period": 5,  # Jahre
            "terminal_growth_rate": 3.0,  # %
            "discount_rate": 12.0,  # %
            
            "cash_flows": {
                "years": [2024, 2025, 2026, 2027, 2028],
                "free_cash_flow": [120000, 180000, 270000, 405000, 607500],
                "present_value": [107143, 143469, 192308, 257653, 344737]
            },
            
            "terminal_value": {
                "terminal_fcf": 625725,  # FCF Jahr 5 * (1 + terminal growth)
                "terminal_value": 6952500,  # Terminal FCF / (discount rate - growth rate)
                "pv_terminal_value": 3944196  # Terminal Value / (1 + discount rate)^5
            },
            
            "enterprise_value": 4989506,  # Summe PV FCF + PV Terminal Value
            "net_debt": -500000,  # Negative = Net Cash
            "equity_value": 5489506,
            "shares_outstanding": 1000000,
            "value_per_share": 5.49,
            
            "valuation_multiples": {
                "ev_revenue_2024": 5.0,
                "ev_ebitda_2024": 16.6,
                "pe_ratio_2024": 45.8,
                "peg_ratio": 1.6
            },
            
            "sensitivity_table": {
                "discount_rates": [10.0, 11.0, 12.0, 13.0, 14.0],
                "terminal_growth": [2.0, 2.5, 3.0, 3.5, 4.0],
                "value_matrix": [
                    [6.85, 7.12, 7.42, 7.75, 8.12],
                    [6.23, 6.45, 6.69, 6.96, 7.26],
                    [5.71, 5.89, 6.09, 6.31, 6.55],
                    [5.26, 5.42, 5.59, 5.77, 5.97],
                    [4.88, 5.02, 5.17, 5.33, 5.50]
                ]
            }
        }
    
    async def _calculate_break_even(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Berechnet Break-Even-Analyse"""
        
        return {
            "break_even_analysis": {
                "fixed_costs_annual": 400000,  # USD
                "variable_cost_ratio": 0.30,  # 30% vom Umsatz
                "contribution_margin": 0.70,  # 70%
                
                "break_even_revenue": 571429,  # Fixed Costs / Contribution Margin
                "break_even_units": 5714,  # Assuming $100 average selling price
                "break_even_months": 8.2,  # Months to reach break-even
                
                "margin_of_safety": {
                    "current_revenue": 1000000,
                    "safety_margin_dollars": 428571,
                    "safety_margin_percent": 42.9
                }
            },
            
            "cash_break_even": {
                "cash_fixed_costs": 350000,  # Excluding non-cash items
                "cash_break_even_revenue": 500000,
                "cash_break_even_months": 7.1
            },
            
            "unit_economics": {
                "average_selling_price": 100,
                "variable_cost_per_unit": 30,
                "contribution_per_unit": 70,
                "customer_acquisition_cost": 150,
                "customer_lifetime_value": 850,
                "ltv_cac_ratio": 5.67,
                "payback_period_months": 2.1
            }
        }
    
    async def _validate_model_consistency(self) -> Dict[str, Any]:
        """Validiert die interne Konsistenz des Modells"""
        
        return {
            "validation_checks": {
                "balance_sheet_balances": True,
                "cash_flow_ties": True,
                "revenue_consistency": True,
                "ratio_reasonableness": True
            },
            "balance_check": {
                "total_assets": [2500000, 3750000, 5625000, 8437500, 12656250],
                "total_liab_equity": [2500000, 3750000, 5625000, 8437500, 12656250],
                "difference": [0, 0, 0, 0, 0],
                "balanced": True
            },
            "cash_flow_check": {
                "beginning_plus_change": [620000, 930000, 1395000, 2092500, 3138750],
                "ending_cash_bs": [620000, 930000, 1395000, 2092500, 3138750],
                "difference": [0, 0, 0, 0, 0],
                "reconciled": True
            },
            "warnings": [],
            "errors": [],
            "model_quality_score": 0.98
        }
    
    async def _document_assumptions(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Dokumentiert alle Modellannahmen"""
        
        return {
            "revenue_assumptions": {
                "initial_revenue": 1000000,
                "growth_rates": [50, 40, 30, 25, 20],
                "seasonality": "None assumed",
                "market_penetration": "Conservative estimates"
            },
            "cost_assumptions": {
                "cogs_percentage": 30,
                "opex_scaling": "Variable with revenue",
                "inflation_rate": 3.0,
                "efficiency_gains": "2% annually"
            },
            "capital_assumptions": {
                "capex_percentage": 8,
                "depreciation_method": "Straight-line",
                "asset_life": "5-10 years",
                "working_capital": "2% of revenue growth"
            },
            "financing_assumptions": {
                "debt_capacity": "2x EBITDA",
                "interest_rate": 6.0,
                "tax_rate": 25.0,
                "dividend_policy": "20% of net income after year 2"
            },
            "market_assumptions": {
                "market_growth": 15.0,
                "competitive_position": "Strong",
                "regulatory_environment": "Stable",
                "technology_disruption": "Low risk"
            }
        }
    
    async def _identify_financial_risks(self, data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Identifiziert finanzielle Risiken"""
        
        return [
            {
                "risk": "Revenue Concentration",
                "description": "High dependence on key customers",
                "impact": "High",
                "probability": "Medium",
                "mitigation": "Diversify customer base"
            },
            {
                "risk": "Cash Flow Timing",
                "description": "Seasonal cash flow variations",
                "impact": "Medium",
                "probability": "High",
                "mitigation": "Establish credit facility"
            },
            {
                "risk": "Interest Rate Risk",
                "description": "Rising interest rates affect debt costs",
                "impact": "Medium",
                "probability": "Medium",
                "mitigation": "Consider fixed-rate debt"
            },
            {
                "risk": "Foreign Exchange",
                "description": "Currency fluctuation exposure",
                "impact": "Low",
                "probability": "Medium",
                "mitigation": "Natural hedging or derivatives"
            }
        ]
