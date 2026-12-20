"""SQL Generator wrapping the LLM provider with grounded schema formatting and metadata tracking."""

from __future__ import annotations

from core.models import (
    DatabaseSchema,
    IntermediateQueryPlan,
    RetrievedSchemaContext,
    SQLCandidate,
)
from llm.provider import BaseLLMProvider
from retrieval.schema_retriever import format_schema_for_prompt


class SQLGenerator:
    """Generates dialect-specific SQL candidates from validated IntermediateQueryPlan + retrieved schema."""

    def __init__(self, provider: BaseLLMProvider) -> None:
        self.provider = provider

    def generate(
        self,
        question: str,
        plan: IntermediateQueryPlan,
        retrieved: RetrievedSchemaContext,
        full_schema: DatabaseSchema,
        dialect: str = "duckdb",
    ) -> SQLCandidate:
        schema_prompt = format_schema_for_prompt(
            retrieved.tables,
            full_schema.foreign_keys,
            retrieved.relevant_metrics,
        )
        completion = self.provider.generate_sql(
            question=question,
            schema_prompt=schema_prompt,
            plan=plan,
            retrieved=retrieved,
            dialect=dialect,
        )
        return SQLCandidate(
            sql=completion.sql,
            dialect=dialect,
            generator_mode=completion.model_name,
            explanation=completion.explanation,
            tables_referenced=list(plan.source_tables),
            columns_referenced=list(plan.selected_columns),
            metric_definitions_applied=[m.name for m in retrieved.relevant_metrics],
            model_latency_ms=completion.latency_ms,
            prompt_tokens=completion.prompt_tokens,
            completion_tokens=completion.completion_tokens,
        )
