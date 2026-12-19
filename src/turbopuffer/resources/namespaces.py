# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Any, Dict, Iterable, Optional, cast

import httpx2

from ..types import (
    DistanceMetric,
    VectorEncoding,
    RerankModelParams,
    CopyFromNamespaceParams,
    BranchFromNamespaceParams,
    namespace_query_params,
    namespace_write_params,
    namespace_recall_params,
    namespace_copy_from_params,
    namespace_branch_from_params,
    namespace_multi_query_params,
    namespace_explain_query_params,
    namespace_update_schema_params,
    namespace_start_copy_from_params,
    namespace_update_metadata_params,
)
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.id_param import IDParam
from ..types.row_param import RowParam
from ..types.columns_param import ColumnsParam
from ..types.distance_metric import DistanceMetric
from ..types.vector_encoding import VectorEncoding
from ..types.encryption_param import EncryptionParam
from ..types.namespace_metadata import NamespaceMetadata
from ..types.rerank_model_params import RerankModelParams
from ..types.sharding_config_param import ShardingConfigParam
from ..types.attribute_schema_param import AttributeSchemaParam
from ..types.operation_cancellation import OperationCancellation
from ..types.include_attributes_param import IncludeAttributesParam
from ..types.namespace_query_response import NamespaceQueryResponse
from ..types.namespace_write_response import NamespaceWriteResponse
from ..types.namespace_recall_response import NamespaceRecallResponse
from ..types.namespace_schema_response import NamespaceSchemaResponse
from ..types.copy_from_namespace_params import CopyFromNamespaceParams
from ..types.branch_from_namespace_params import BranchFromNamespaceParams
from ..types.namespace_copy_from_response import NamespaceCopyFromResponse
from ..types.copy_from_namespace_operation import CopyFromNamespaceOperation
from ..types.namespace_delete_all_response import NamespaceDeleteAllResponse
from ..types.namespace_branch_from_response import NamespaceBranchFromResponse
from ..types.namespace_multi_query_response import NamespaceMultiQueryResponse
from ..types.namespace_explain_query_response import NamespaceExplainQueryResponse
from ..types.namespace_update_schema_response import NamespaceUpdateSchemaResponse
from ..types.namespace_hint_cache_warm_response import NamespaceHintCacheWarmResponse
from ..types.namespace_start_copy_from_response import NamespaceStartCopyFromResponse

__all__ = ["NamespacesResource", "AsyncNamespacesResource"]

# Custom (non-generated) imports. Kept below `__all__` rather than in the
# import block above so that generator changes to imports never conflict with
# this line when custom code is merged.
from ..types.custom import Filter, RankBy, GroupBy, RerankBy, AggregateBy


class NamespacesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> NamespacesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/turbopuffer/turbopuffer-python#accessing-raw-response-data-eg-headers
        """
        return NamespacesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> NamespacesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/turbopuffer/turbopuffer-python#with_streaming_response
        """
        return NamespacesResourceWithStreamingResponse(self)

    def branch_from(
        self,
        *,
        namespace: str | None = None,
        source_namespace: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceBranchFromResponse:
        """Create an instant, copy-on-write clone of a namespace.

        See
        https://turbopuffer.com/docs/branching.

        Args:
          source_namespace: The namespace to create an instant, copy-on-write clone of.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return self._post(
            path_template("/v2/namespaces/{namespace}?stainless_overload=branchFrom", namespace=namespace),
            body=maybe_transform(
                {"source_namespace": source_namespace}, namespace_branch_from_params.NamespaceBranchFromParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceBranchFromResponse,
        )

    def cancel_copy_from(
        self,
        token: str,
        *,
        namespace: str | None = None,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> OperationCancellation:
        """Request cancellation of an asynchronous copy.

        Only `copy_from_namespace`
        supports cancellation currently. Requires write access to the destination
        namespace. Poll with the same token to check the outcome. A cancelled copy has
        `result.error.status_code` set to 410. The copy can still succeed if it finishes
        before cancellation takes effect. Cancellation does not undo committed writes or
        their charges.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not token:
            raise ValueError(f"Expected a non-empty value for `token` but received {token!r}")
        return cast(
            OperationCancellation,
            self._delete(
                path_template(
                    "/v1/namespaces/{namespace}/operations/{token}?stainless_overload=cancelCopyFrom",
                    namespace=namespace,
                    token=token,
                ),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(
                    Any, OperationCancellation
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    def cancel_operation(
        self,
        token: str,
        *,
        namespace: str | None = None,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> OperationCancellation:
        """Request cancellation of an asynchronous operation.

        Requires write access to the
        namespace. Currently, only `copy_from_namespace` supports cancellation. Other
        operation types return HTTP 400. The operation can finish before cancellation
        takes effect. Poll with the same token until `status` is `finished`. If the
        operation was cancelled, `result.error.status_code` is 410. Cancellation does
        not undo committed writes or their charges. See
        https://turbopuffer.com/docs/api-overview#cancelling-an-operation.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not token:
            raise ValueError(f"Expected a non-empty value for `token` but received {token!r}")
        return cast(
            OperationCancellation,
            self._delete(
                path_template("/v1/namespaces/{namespace}/operations/{token}", namespace=namespace, token=token),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(
                    Any, OperationCancellation
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    def copy_from(
        self,
        *,
        namespace: str | None = None,
        source_namespace: str,
        dest_encryption: EncryptionParam | Omit = omit,
        source_api_key: str | Omit = omit,
        source_region: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceCopyFromResponse:
        """Copy all documents from another namespace into this one.

        See
        https://turbopuffer.com/docs/write#param-copy_from_namespace.

        Args:
          source_namespace: The namespace to copy documents from.

          dest_encryption: (Optional) The encryption configuration for the destination namespace.

          source_api_key: (Optional) An API key for the organization containing the source namespace. Omit
              to copy from the same organization.

          source_region: (Optional) The region of the source namespace, e.g. `aws-us-east-1`. Omit to
              copy from the same region.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return self._post(
            path_template("/v2/namespaces/{namespace}?stainless_overload=copyFrom", namespace=namespace),
            body=maybe_transform(
                {
                    "source_namespace": source_namespace,
                    "dest_encryption": dest_encryption,
                    "source_api_key": source_api_key,
                    "source_region": source_region,
                },
                namespace_copy_from_params.NamespaceCopyFromParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceCopyFromResponse,
        )

    def delete_all(
        self,
        *,
        namespace: str | None = None,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceDeleteAllResponse:
        """Delete a namespace and all of its documents.

        This can't be undone. See
        https://turbopuffer.com/docs/delete-namespace.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return self._delete(
            path_template("/v2/namespaces/{namespace}", namespace=namespace),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceDeleteAllResponse,
        )

    def explain_query(
        self,
        *,
        namespace: str | None = None,
        aggregate_by: Dict[str, AggregateBy] | Omit = omit,
        compute_attributes: Dict[str, object] | Omit = omit,
        consistency: namespace_explain_query_params.Consistency | Omit = omit,
        distance_metric: DistanceMetric | Omit = omit,
        exclude_attributes: SequenceNotStr[str] | Omit = omit,
        filters: Filter | Omit = omit,
        group_by: Iterable[GroupBy] | Omit = omit,
        include_attributes: IncludeAttributesParam | Omit = omit,
        limit: namespace_explain_query_params.Limit | Omit = omit,
        offset: int | Omit = omit,
        rank_by: RankBy | Omit = omit,
        top_k: int | Omit = omit,
        vector_encoding: VectorEncoding | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceExplainQueryResponse:
        """
        Explain a query plan.

        Args:
          aggregate_by: Aggregations to compute over all documents in the namespace that match the
              filters.

          compute_attributes: Computes additional values on documents returned by a query. Each key is the
              name of the computed attribute; each value is an expression describing how to
              compute it.

          consistency: The consistency level for a query.

          distance_metric: A function used to calculate vector similarity.

          exclude_attributes: List of attribute names to exclude from the response. All other attributes will
              be included in the response.

          filters: Exact filters for attributes to refine search results for. Think of it as a SQL
              WHERE clause.

          group_by: Groups documents by the specified attributes (the "group key") before computing
              aggregates. Aggregates are computed separately for each group.

          include_attributes: Whether to include attributes in the response.

          limit: Limits the documents returned. Either a total, or an object that can also limit
              how many documents share the same attribute values. With a model `rerank_by`,
              sets how many candidates to retrieve before reranking.

          offset: Number of documents to skip before returning results. Supported only in v2
              queries with an explicit `rank_by` and `top_k` or `limit`.

          rank_by: How to rank the documents in the namespace.

          top_k: Alias for `limit.total`. The number of results to return.

          vector_encoding: The encoding to use for vectors in the response. Defaults to `float`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return self._post(
            path_template("/v2/namespaces/{namespace}/explain_query", namespace=namespace),
            body=maybe_transform(
                {
                    "aggregate_by": aggregate_by,
                    "compute_attributes": compute_attributes,
                    "consistency": consistency,
                    "distance_metric": distance_metric,
                    "exclude_attributes": exclude_attributes,
                    "filters": filters,
                    "group_by": group_by,
                    "include_attributes": include_attributes,
                    "limit": limit,
                    "offset": offset,
                    "rank_by": rank_by,
                    "top_k": top_k,
                    "vector_encoding": vector_encoding,
                },
                namespace_explain_query_params.NamespaceExplainQueryParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceExplainQueryResponse,
        )

    def hint_cache_warm(
        self,
        *,
        namespace: str | None = None,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceHintCacheWarmResponse:
        """Signal turbopuffer to prepare for low-latency requests.

        See
        https://turbopuffer.com/docs/warm-cache.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return self._get(
            path_template("/v1/namespaces/{namespace}/hint_cache_warm", namespace=namespace),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceHintCacheWarmResponse,
        )

    def metadata(
        self,
        *,
        namespace: str | None = None,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceMetadata:
        """Get metadata about a namespace.

        See https://turbopuffer.com/docs/metadata.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return self._get(
            path_template("/v2/namespaces/{namespace}/metadata", namespace=namespace),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceMetadata,
        )

    def multi_query(
        self,
        *,
        namespace: str | None = None,
        queries: Iterable[namespace_multi_query_params.Query],
        consistency: namespace_multi_query_params.Consistency | Omit = omit,
        limit: namespace_multi_query_params.Limit | Omit = omit,
        offset: int | Omit = omit,
        rerank_by: RerankBy | Omit = omit,
        vector_encoding: VectorEncoding | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceMultiQueryResponse:
        """
        Run multiple queries against a namespace concurrently, such as for a hybrid
        search. Returns each query's results separately, or a single combined list when
        `rerank_by` is set. See https://turbopuffer.com/docs/query#multi-queries.

        Args:
          queries: The queries to run. Each query has the same parameters as a single query.

          consistency: The consistency level for a query.

          limit: Limits the total number of reranked documents returned.

          offset: Number of reranked documents to skip before returning results. Requires
              `rerank_by` and `limit`.

          rerank_by: How to combine the rows returned by each sub-query into a single ranked list.

          vector_encoding: The encoding to use for vectors in the response. Defaults to `float`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return self._post(
            path_template("/v2/namespaces/{namespace}/query?stainless_overload=multiQuery", namespace=namespace),
            body=maybe_transform(
                {
                    "queries": queries,
                    "consistency": consistency,
                    "limit": limit,
                    "offset": offset,
                    "rerank_by": rerank_by,
                    "vector_encoding": vector_encoding,
                },
                namespace_multi_query_params.NamespaceMultiQueryParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceMultiQueryResponse,
        )

    def poll_copy_from(
        self,
        token: str,
        *,
        namespace: str | None = None,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> CopyFromNamespaceOperation:
        """Retrieve the current status of a copy operation.

        See
        https://turbopuffer.com/docs/api-overview#asynchronous-requests.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not token:
            raise ValueError(f"Expected a non-empty value for `token` but received {token!r}")
        return cast(
            CopyFromNamespaceOperation,
            self._get(
                path_template(
                    "/v1/namespaces/{namespace}/operations/{token}?stainless_overload=pollCopyFrom",
                    namespace=namespace,
                    token=token,
                ),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(
                    Any, CopyFromNamespaceOperation
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    def query(
        self,
        *,
        namespace: str | None = None,
        aggregate_by: Dict[str, AggregateBy] | Omit = omit,
        compute_attributes: Dict[str, object] | Omit = omit,
        consistency: namespace_query_params.Consistency | Omit = omit,
        distance_metric: DistanceMetric | Omit = omit,
        exclude_attributes: SequenceNotStr[str] | Omit = omit,
        filters: Filter | Omit = omit,
        group_by: Iterable[GroupBy] | Omit = omit,
        include_attributes: IncludeAttributesParam | Omit = omit,
        limit: namespace_query_params.Limit | Omit = omit,
        offset: int | Omit = omit,
        rank_by: RankBy | Omit = omit,
        rerank_by: RerankModelParams | Omit = omit,
        top_k: int | Omit = omit,
        vector_encoding: VectorEncoding | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceQueryResponse:
        """Query, filter, full-text search and vector search documents.

        See
        https://turbopuffer.com/docs/query.

        Args:
          aggregate_by: Aggregations to compute over all documents in the namespace that match the
              filters.

          compute_attributes: Computes additional values on documents returned by a query. Each key is the
              name of the computed attribute; each value is an expression describing how to
              compute it.

          consistency: The consistency level for a query.

          distance_metric: A function used to calculate vector similarity.

          exclude_attributes: List of attribute names to exclude from the response. All other attributes will
              be included in the response.

          filters: Exact filters for attributes to refine search results for. Think of it as a SQL
              WHERE clause.

          group_by: Groups documents by the specified attributes (the "group key") before computing
              aggregates. Aggregates are computed separately for each group.

          include_attributes: Whether to include attributes in the response.

          limit: Limits the documents returned. Either a total, or an object that can also limit
              how many documents share the same attribute values. With a model `rerank_by`,
              sets how many candidates to retrieve before reranking.

          offset: Number of documents to skip before returning results. Supported only in v2
              queries with an explicit `rank_by` and `top_k` or `limit`.

          rank_by: How to rank the documents in the namespace.

          rerank_by: Rerank retrieved candidates with a model.

          top_k: Alias for `limit.total`. The number of results to return.

          vector_encoding: The encoding to use for vectors in the response. Defaults to `float`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return self._post(
            path_template("/v2/namespaces/{namespace}/query", namespace=namespace),
            body=maybe_transform(
                {
                    "aggregate_by": aggregate_by,
                    "compute_attributes": compute_attributes,
                    "consistency": consistency,
                    "distance_metric": distance_metric,
                    "exclude_attributes": exclude_attributes,
                    "filters": filters,
                    "group_by": group_by,
                    "include_attributes": include_attributes,
                    "limit": limit,
                    "offset": offset,
                    "rank_by": rank_by,
                    "rerank_by": rerank_by,
                    "top_k": top_k,
                    "vector_encoding": vector_encoding,
                },
                namespace_query_params.NamespaceQueryParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceQueryResponse,
        )

    def recall(
        self,
        *,
        namespace: str | None = None,
        filters: object | Omit = omit,
        include_ground_truth: bool | Omit = omit,
        num: int | Omit = omit,
        rank_by: object | Omit = omit,
        top_k: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceRecallResponse:
        """Evaluate recall.

        Runs a sample of approximate nearest neighbor (ANN) searches
        alongside exhaustive searches for the same query vectors, and reports how many
        of the true nearest neighbors the ANN searches found. See
        https://turbopuffer.com/docs/recall.

        Args:
          filters: Filter by attributes. Same syntax as the query endpoint.

          include_ground_truth: Include ground truth data (query vectors and true nearest neighbors) in the
              response.

          num: The number of searches to run. Defaults to 25 when `rank_by` is omitted. When
              `rank_by` is set, omit `num` or set it to 1.

          rank_by: The ranking function to evaluate recall for. If provided, `num` must be either
              null or 1.

          top_k: Search for `top_k` nearest neighbors.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return self._post(
            path_template("/v1/namespaces/{namespace}/_debug/recall", namespace=namespace),
            body=maybe_transform(
                {
                    "filters": filters,
                    "include_ground_truth": include_ground_truth,
                    "num": num,
                    "rank_by": rank_by,
                    "top_k": top_k,
                },
                namespace_recall_params.NamespaceRecallParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceRecallResponse,
        )

    def schema(
        self,
        *,
        namespace: str | None = None,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceSchemaResponse:
        """Get namespace schema.

        See https://turbopuffer.com/docs/schema.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return self._get(
            path_template("/v1/namespaces/{namespace}/schema", namespace=namespace),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceSchemaResponse,
        )

    def start_copy_from(
        self,
        *,
        namespace: str | None = None,
        source_namespace: str,
        dest_encryption: EncryptionParam | Omit = omit,
        source_api_key: str | Omit = omit,
        source_region: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceStartCopyFromResponse:
        """Start copying all documents from another namespace into this one.

        Returns an
        operation token without waiting for the copy to finish. Use the token to poll
        for progress and the result or to request cancellation. See
        https://turbopuffer.com/docs/api-overview#asynchronous-requests.

        Args:
          source_namespace: The namespace to copy documents from.

          dest_encryption: (Optional) The encryption configuration for the destination namespace.

          source_api_key: (Optional) An API key for the organization containing the source namespace. Omit
              to copy from the same organization.

          source_region: (Optional) The region of the source namespace, e.g. `aws-us-east-1`. Omit to
              copy from the same region.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return self._post(
            path_template("/v2/namespaces/{namespace}/async?stainless_overload=startCopyFrom", namespace=namespace),
            body=maybe_transform(
                {
                    "source_namespace": source_namespace,
                    "dest_encryption": dest_encryption,
                    "source_api_key": source_api_key,
                    "source_region": source_region,
                },
                namespace_start_copy_from_params.NamespaceStartCopyFromParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceStartCopyFromResponse,
        )

    def update_metadata(
        self,
        *,
        namespace: str | None = None,
        pinning: Optional[namespace_update_metadata_params.Pinning] | Omit = omit,
        read_only: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceMetadata:
        """Update metadata configuration for a namespace.

        See
        https://turbopuffer.com/docs/metadata#change-metadata.

        Args:
          pinning: Configuration for namespace pinning.

              - Missing field: no change to pinning configuration
              - `null` or `false`: explicitly remove pinning
              - `true`: enable pinning with default configuration
              - Object: set pinning configuration

          read_only: Set to `true` to reject document and schema writes, or `false` to allow them.
              Writes already in progress may still commit. Metadata updates remain available.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return self._patch(
            path_template("/v1/namespaces/{namespace}/metadata", namespace=namespace),
            body=maybe_transform(
                {
                    "pinning": pinning,
                    "read_only": read_only,
                },
                namespace_update_metadata_params.NamespaceUpdateMetadataParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceMetadata,
        )

    def update_schema(
        self,
        *,
        namespace: str | None = None,
        schema: Dict[str, AttributeSchemaParam] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceUpdateSchemaResponse:
        """Update namespace schema.

        See
        https://turbopuffer.com/docs/schema#change-the-schema.

        Args:
          schema: The desired schema for the namespace.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return self._post(
            path_template("/v1/namespaces/{namespace}/schema", namespace=namespace),
            body=maybe_transform(schema, namespace_update_schema_params.NamespaceUpdateSchemaParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceUpdateSchemaResponse,
        )

    def write(
        self,
        *,
        namespace: str | None = None,
        branch_from_namespace: BranchFromNamespaceParams | Omit = omit,
        copy_from_namespace: CopyFromNamespaceParams | Omit = omit,
        create_namespace: bool | Omit = omit,
        delete_by_filter: Filter | Omit = omit,
        delete_by_filter_allow_partial: bool | Omit = omit,
        delete_condition: Filter | Omit = omit,
        deletes: SequenceNotStr[IDParam] | Omit = omit,
        disable_backpressure: bool | Omit = omit,
        distance_metric: DistanceMetric | Omit = omit,
        encryption: EncryptionParam | Omit = omit,
        patch_by_filter: namespace_write_params.PatchByFilter | Omit = omit,
        patch_by_filter_allow_partial: bool | Omit = omit,
        patch_columns: ColumnsParam | Omit = omit,
        patch_condition: Filter | Omit = omit,
        patch_rows: Iterable[RowParam] | Omit = omit,
        return_affected_ids: bool | Omit = omit,
        schema: Dict[str, AttributeSchemaParam] | Omit = omit,
        sharding: ShardingConfigParam | Omit = omit,
        upsert_columns: ColumnsParam | Omit = omit,
        upsert_condition: Filter | Omit = omit,
        upsert_rows: Iterable[RowParam] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceWriteResponse:
        """Create, update, or delete documents.

        See https://turbopuffer.com/docs/write.

        Args:
          branch_from_namespace: Creates an instant, copy-on-write clone of another namespace. The destination
              namespace must be empty. After branching, writes to either namespace don't
              affect the other.

          copy_from_namespace: Copies all documents from another namespace into this one. The destination
              namespace must be empty. Either the name of a namespace in the same organization
              and region, or a configuration object to copy from another organization or
              region.

          create_namespace: If `true`, ensures the namespace is created, even if the request writes no
              documents. Creating an empty namespace requires the `id` type to be declared in
              `schema`. If `false`, a namespace is never created, and a 404 is returned if it
              does not exist. If omitted, a namespace is created by the first request that
              writes documents.

          delete_by_filter: Deletes every document that matches this filter. Uses the same syntax as
              `filters` in a query. Applied before any other write operations in the same
              request. `delete_condition` doesn't apply to it.

          delete_by_filter_allow_partial: If `true`, a `delete_by_filter` that matches more than the maximum number of
              documents (see https://turbopuffer.com/docs/limits) deletes up to that maximum,
              and sets `rows_remaining` in the response if more documents may match. Repeat
              the request to delete the rest. If `false`, such a request fails and deletes
              nothing.

          delete_condition: A condition evaluated against the current value of each document targeted by a
              delete write. Only documents that pass the condition are deleted.

          deletes: The IDs of documents to delete.

          disable_backpressure: Disables write throttling (HTTP 429 responses) when a namespace's unindexed data
              exceeds its limit, such as during initial data loading or bulk updates. While
              over the limit, strongly consistent queries fail, so use eventual consistency
              instead, which searches only part of the unindexed data.

          distance_metric: A function used to calculate vector similarity.

          encryption: The encryption configuration for a namespace.

          patch_by_filter: Sets the attributes in `patch` on every document that matches `filters`. Applied
              after `delete_by_filter` but before any other write operations in the same
              request.

          patch_by_filter_allow_partial: If `true`, a `patch_by_filter` that matches more than the maximum number of
              documents (see https://turbopuffer.com/docs/limits) patches up to that maximum,
              and sets `rows_remaining` in the response if more documents may match. Repeat
              the request to patch the rest. If `false`, such a request fails and patches
              nothing.

          patch_columns: Documents to patch, in a columnar format. Like `upsert_columns`, but only the
              specified attributes are written. Patches to IDs that don't exist are ignored.
              Vector attributes and embedding sources can't be patched.

          patch_condition: A condition evaluated against the current value of each document targeted by a
              patch write. Only documents that pass the condition are patched.

          patch_rows: Documents to patch, in a row-based format. Like `upsert_rows`, but only the
              specified attributes are written. Patches to IDs that don't exist are ignored.
              Vector attributes and embedding sources can't be patched.

          return_affected_ids: If true, return the IDs of affected rows (deleted, patched, upserted) in the
              response. For filtered and conditional writes, only IDs for writes that
              succeeded will be included.

          schema: The schema of the attributes attached to the documents.

          sharding: Configuration for namespace sharding, which partitions a namespace's documents
              across multiple internal shards to scale indexing and query throughput beyond a
              single machine. Sharding can only be configured on a namespace's inaugural
              write, and cannot be added to or changed on an existing namespace.

          upsert_columns: Documents to upsert, in a columnar format. Existing documents with matching IDs
              are overwritten entirely. Use `patch_columns` to update only specific
              attributes.

          upsert_condition: A condition evaluated against the current value of each document targeted by an
              upsert write. Only documents that pass the condition are upserted.

          upsert_rows: Documents to upsert, in a row-based format. Each row has an `id` and any number
              of other attributes. Existing documents with matching IDs are overwritten
              entirely. Use `patch_rows` to update only specific attributes. If the namespace
              has vector attributes, every document must include all of them.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return self._post(
            path_template("/v2/namespaces/{namespace}", namespace=namespace),
            body=maybe_transform(
                {
                    "branch_from_namespace": branch_from_namespace,
                    "copy_from_namespace": copy_from_namespace,
                    "create_namespace": create_namespace,
                    "delete_by_filter": delete_by_filter,
                    "delete_by_filter_allow_partial": delete_by_filter_allow_partial,
                    "delete_condition": delete_condition,
                    "deletes": deletes,
                    "disable_backpressure": disable_backpressure,
                    "distance_metric": distance_metric,
                    "encryption": encryption,
                    "patch_by_filter": patch_by_filter,
                    "patch_by_filter_allow_partial": patch_by_filter_allow_partial,
                    "patch_columns": patch_columns,
                    "patch_condition": patch_condition,
                    "patch_rows": patch_rows,
                    "return_affected_ids": return_affected_ids,
                    "schema": schema,
                    "sharding": sharding,
                    "upsert_columns": upsert_columns,
                    "upsert_condition": upsert_condition,
                    "upsert_rows": upsert_rows,
                },
                namespace_write_params.NamespaceWriteParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceWriteResponse,
        )

    def exists(self) -> bool:
        """Check whether the namespace exists."""
        from .._exceptions import NotFoundError

        try:
            self.schema()
            return True
        except NotFoundError:
            return False


class AsyncNamespacesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncNamespacesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/turbopuffer/turbopuffer-python#accessing-raw-response-data-eg-headers
        """
        return AsyncNamespacesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncNamespacesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/turbopuffer/turbopuffer-python#with_streaming_response
        """
        return AsyncNamespacesResourceWithStreamingResponse(self)

    async def branch_from(
        self,
        *,
        namespace: str | None = None,
        source_namespace: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceBranchFromResponse:
        """Create an instant, copy-on-write clone of a namespace.

        See
        https://turbopuffer.com/docs/branching.

        Args:
          source_namespace: The namespace to create an instant, copy-on-write clone of.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return await self._post(
            path_template("/v2/namespaces/{namespace}?stainless_overload=branchFrom", namespace=namespace),
            body=await async_maybe_transform(
                {"source_namespace": source_namespace}, namespace_branch_from_params.NamespaceBranchFromParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceBranchFromResponse,
        )

    async def cancel_copy_from(
        self,
        token: str,
        *,
        namespace: str | None = None,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> OperationCancellation:
        """Request cancellation of an asynchronous copy.

        Only `copy_from_namespace`
        supports cancellation currently. Requires write access to the destination
        namespace. Poll with the same token to check the outcome. A cancelled copy has
        `result.error.status_code` set to 410. The copy can still succeed if it finishes
        before cancellation takes effect. Cancellation does not undo committed writes or
        their charges.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not token:
            raise ValueError(f"Expected a non-empty value for `token` but received {token!r}")
        return cast(
            OperationCancellation,
            await self._delete(
                path_template(
                    "/v1/namespaces/{namespace}/operations/{token}?stainless_overload=cancelCopyFrom",
                    namespace=namespace,
                    token=token,
                ),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(
                    Any, OperationCancellation
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    async def cancel_operation(
        self,
        token: str,
        *,
        namespace: str | None = None,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> OperationCancellation:
        """Request cancellation of an asynchronous operation.

        Requires write access to the
        namespace. Currently, only `copy_from_namespace` supports cancellation. Other
        operation types return HTTP 400. The operation can finish before cancellation
        takes effect. Poll with the same token until `status` is `finished`. If the
        operation was cancelled, `result.error.status_code` is 410. Cancellation does
        not undo committed writes or their charges. See
        https://turbopuffer.com/docs/api-overview#cancelling-an-operation.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not token:
            raise ValueError(f"Expected a non-empty value for `token` but received {token!r}")
        return cast(
            OperationCancellation,
            await self._delete(
                path_template("/v1/namespaces/{namespace}/operations/{token}", namespace=namespace, token=token),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(
                    Any, OperationCancellation
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    async def copy_from(
        self,
        *,
        namespace: str | None = None,
        source_namespace: str,
        dest_encryption: EncryptionParam | Omit = omit,
        source_api_key: str | Omit = omit,
        source_region: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceCopyFromResponse:
        """Copy all documents from another namespace into this one.

        See
        https://turbopuffer.com/docs/write#param-copy_from_namespace.

        Args:
          source_namespace: The namespace to copy documents from.

          dest_encryption: (Optional) The encryption configuration for the destination namespace.

          source_api_key: (Optional) An API key for the organization containing the source namespace. Omit
              to copy from the same organization.

          source_region: (Optional) The region of the source namespace, e.g. `aws-us-east-1`. Omit to
              copy from the same region.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return await self._post(
            path_template("/v2/namespaces/{namespace}?stainless_overload=copyFrom", namespace=namespace),
            body=await async_maybe_transform(
                {
                    "source_namespace": source_namespace,
                    "dest_encryption": dest_encryption,
                    "source_api_key": source_api_key,
                    "source_region": source_region,
                },
                namespace_copy_from_params.NamespaceCopyFromParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceCopyFromResponse,
        )

    async def delete_all(
        self,
        *,
        namespace: str | None = None,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceDeleteAllResponse:
        """Delete a namespace and all of its documents.

        This can't be undone. See
        https://turbopuffer.com/docs/delete-namespace.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return await self._delete(
            path_template("/v2/namespaces/{namespace}", namespace=namespace),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceDeleteAllResponse,
        )

    async def explain_query(
        self,
        *,
        namespace: str | None = None,
        aggregate_by: Dict[str, AggregateBy] | Omit = omit,
        compute_attributes: Dict[str, object] | Omit = omit,
        consistency: namespace_explain_query_params.Consistency | Omit = omit,
        distance_metric: DistanceMetric | Omit = omit,
        exclude_attributes: SequenceNotStr[str] | Omit = omit,
        filters: Filter | Omit = omit,
        group_by: Iterable[GroupBy] | Omit = omit,
        include_attributes: IncludeAttributesParam | Omit = omit,
        limit: namespace_explain_query_params.Limit | Omit = omit,
        offset: int | Omit = omit,
        rank_by: RankBy | Omit = omit,
        top_k: int | Omit = omit,
        vector_encoding: VectorEncoding | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceExplainQueryResponse:
        """
        Explain a query plan.

        Args:
          aggregate_by: Aggregations to compute over all documents in the namespace that match the
              filters.

          compute_attributes: Computes additional values on documents returned by a query. Each key is the
              name of the computed attribute; each value is an expression describing how to
              compute it.

          consistency: The consistency level for a query.

          distance_metric: A function used to calculate vector similarity.

          exclude_attributes: List of attribute names to exclude from the response. All other attributes will
              be included in the response.

          filters: Exact filters for attributes to refine search results for. Think of it as a SQL
              WHERE clause.

          group_by: Groups documents by the specified attributes (the "group key") before computing
              aggregates. Aggregates are computed separately for each group.

          include_attributes: Whether to include attributes in the response.

          limit: Limits the documents returned. Either a total, or an object that can also limit
              how many documents share the same attribute values. With a model `rerank_by`,
              sets how many candidates to retrieve before reranking.

          offset: Number of documents to skip before returning results. Supported only in v2
              queries with an explicit `rank_by` and `top_k` or `limit`.

          rank_by: How to rank the documents in the namespace.

          top_k: Alias for `limit.total`. The number of results to return.

          vector_encoding: The encoding to use for vectors in the response. Defaults to `float`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return await self._post(
            path_template("/v2/namespaces/{namespace}/explain_query", namespace=namespace),
            body=await async_maybe_transform(
                {
                    "aggregate_by": aggregate_by,
                    "compute_attributes": compute_attributes,
                    "consistency": consistency,
                    "distance_metric": distance_metric,
                    "exclude_attributes": exclude_attributes,
                    "filters": filters,
                    "group_by": group_by,
                    "include_attributes": include_attributes,
                    "limit": limit,
                    "offset": offset,
                    "rank_by": rank_by,
                    "top_k": top_k,
                    "vector_encoding": vector_encoding,
                },
                namespace_explain_query_params.NamespaceExplainQueryParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceExplainQueryResponse,
        )

    async def hint_cache_warm(
        self,
        *,
        namespace: str | None = None,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceHintCacheWarmResponse:
        """Signal turbopuffer to prepare for low-latency requests.

        See
        https://turbopuffer.com/docs/warm-cache.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return await self._get(
            path_template("/v1/namespaces/{namespace}/hint_cache_warm", namespace=namespace),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceHintCacheWarmResponse,
        )

    async def metadata(
        self,
        *,
        namespace: str | None = None,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceMetadata:
        """Get metadata about a namespace.

        See https://turbopuffer.com/docs/metadata.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return await self._get(
            path_template("/v2/namespaces/{namespace}/metadata", namespace=namespace),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceMetadata,
        )

    async def multi_query(
        self,
        *,
        namespace: str | None = None,
        queries: Iterable[namespace_multi_query_params.Query],
        consistency: namespace_multi_query_params.Consistency | Omit = omit,
        limit: namespace_multi_query_params.Limit | Omit = omit,
        offset: int | Omit = omit,
        rerank_by: RerankBy | Omit = omit,
        vector_encoding: VectorEncoding | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceMultiQueryResponse:
        """
        Run multiple queries against a namespace concurrently, such as for a hybrid
        search. Returns each query's results separately, or a single combined list when
        `rerank_by` is set. See https://turbopuffer.com/docs/query#multi-queries.

        Args:
          queries: The queries to run. Each query has the same parameters as a single query.

          consistency: The consistency level for a query.

          limit: Limits the total number of reranked documents returned.

          offset: Number of reranked documents to skip before returning results. Requires
              `rerank_by` and `limit`.

          rerank_by: How to combine the rows returned by each sub-query into a single ranked list.

          vector_encoding: The encoding to use for vectors in the response. Defaults to `float`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return await self._post(
            path_template("/v2/namespaces/{namespace}/query?stainless_overload=multiQuery", namespace=namespace),
            body=await async_maybe_transform(
                {
                    "queries": queries,
                    "consistency": consistency,
                    "limit": limit,
                    "offset": offset,
                    "rerank_by": rerank_by,
                    "vector_encoding": vector_encoding,
                },
                namespace_multi_query_params.NamespaceMultiQueryParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceMultiQueryResponse,
        )

    async def poll_copy_from(
        self,
        token: str,
        *,
        namespace: str | None = None,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> CopyFromNamespaceOperation:
        """Retrieve the current status of a copy operation.

        See
        https://turbopuffer.com/docs/api-overview#asynchronous-requests.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        if not token:
            raise ValueError(f"Expected a non-empty value for `token` but received {token!r}")
        return cast(
            CopyFromNamespaceOperation,
            await self._get(
                path_template(
                    "/v1/namespaces/{namespace}/operations/{token}?stainless_overload=pollCopyFrom",
                    namespace=namespace,
                    token=token,
                ),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(
                    Any, CopyFromNamespaceOperation
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    async def query(
        self,
        *,
        namespace: str | None = None,
        aggregate_by: Dict[str, AggregateBy] | Omit = omit,
        compute_attributes: Dict[str, object] | Omit = omit,
        consistency: namespace_query_params.Consistency | Omit = omit,
        distance_metric: DistanceMetric | Omit = omit,
        exclude_attributes: SequenceNotStr[str] | Omit = omit,
        filters: Filter | Omit = omit,
        group_by: Iterable[GroupBy] | Omit = omit,
        include_attributes: IncludeAttributesParam | Omit = omit,
        limit: namespace_query_params.Limit | Omit = omit,
        offset: int | Omit = omit,
        rank_by: RankBy | Omit = omit,
        rerank_by: RerankModelParams | Omit = omit,
        top_k: int | Omit = omit,
        vector_encoding: VectorEncoding | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceQueryResponse:
        """Query, filter, full-text search and vector search documents.

        See
        https://turbopuffer.com/docs/query.

        Args:
          aggregate_by: Aggregations to compute over all documents in the namespace that match the
              filters.

          compute_attributes: Computes additional values on documents returned by a query. Each key is the
              name of the computed attribute; each value is an expression describing how to
              compute it.

          consistency: The consistency level for a query.

          distance_metric: A function used to calculate vector similarity.

          exclude_attributes: List of attribute names to exclude from the response. All other attributes will
              be included in the response.

          filters: Exact filters for attributes to refine search results for. Think of it as a SQL
              WHERE clause.

          group_by: Groups documents by the specified attributes (the "group key") before computing
              aggregates. Aggregates are computed separately for each group.

          include_attributes: Whether to include attributes in the response.

          limit: Limits the documents returned. Either a total, or an object that can also limit
              how many documents share the same attribute values. With a model `rerank_by`,
              sets how many candidates to retrieve before reranking.

          offset: Number of documents to skip before returning results. Supported only in v2
              queries with an explicit `rank_by` and `top_k` or `limit`.

          rank_by: How to rank the documents in the namespace.

          rerank_by: Rerank retrieved candidates with a model.

          top_k: Alias for `limit.total`. The number of results to return.

          vector_encoding: The encoding to use for vectors in the response. Defaults to `float`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return await self._post(
            path_template("/v2/namespaces/{namespace}/query", namespace=namespace),
            body=await async_maybe_transform(
                {
                    "aggregate_by": aggregate_by,
                    "compute_attributes": compute_attributes,
                    "consistency": consistency,
                    "distance_metric": distance_metric,
                    "exclude_attributes": exclude_attributes,
                    "filters": filters,
                    "group_by": group_by,
                    "include_attributes": include_attributes,
                    "limit": limit,
                    "offset": offset,
                    "rank_by": rank_by,
                    "rerank_by": rerank_by,
                    "top_k": top_k,
                    "vector_encoding": vector_encoding,
                },
                namespace_query_params.NamespaceQueryParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceQueryResponse,
        )

    async def recall(
        self,
        *,
        namespace: str | None = None,
        filters: object | Omit = omit,
        include_ground_truth: bool | Omit = omit,
        num: int | Omit = omit,
        rank_by: object | Omit = omit,
        top_k: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceRecallResponse:
        """Evaluate recall.

        Runs a sample of approximate nearest neighbor (ANN) searches
        alongside exhaustive searches for the same query vectors, and reports how many
        of the true nearest neighbors the ANN searches found. See
        https://turbopuffer.com/docs/recall.

        Args:
          filters: Filter by attributes. Same syntax as the query endpoint.

          include_ground_truth: Include ground truth data (query vectors and true nearest neighbors) in the
              response.

          num: The number of searches to run. Defaults to 25 when `rank_by` is omitted. When
              `rank_by` is set, omit `num` or set it to 1.

          rank_by: The ranking function to evaluate recall for. If provided, `num` must be either
              null or 1.

          top_k: Search for `top_k` nearest neighbors.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return await self._post(
            path_template("/v1/namespaces/{namespace}/_debug/recall", namespace=namespace),
            body=await async_maybe_transform(
                {
                    "filters": filters,
                    "include_ground_truth": include_ground_truth,
                    "num": num,
                    "rank_by": rank_by,
                    "top_k": top_k,
                },
                namespace_recall_params.NamespaceRecallParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceRecallResponse,
        )

    async def schema(
        self,
        *,
        namespace: str | None = None,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceSchemaResponse:
        """Get namespace schema.

        See https://turbopuffer.com/docs/schema.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return await self._get(
            path_template("/v1/namespaces/{namespace}/schema", namespace=namespace),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceSchemaResponse,
        )

    async def start_copy_from(
        self,
        *,
        namespace: str | None = None,
        source_namespace: str,
        dest_encryption: EncryptionParam | Omit = omit,
        source_api_key: str | Omit = omit,
        source_region: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceStartCopyFromResponse:
        """Start copying all documents from another namespace into this one.

        Returns an
        operation token without waiting for the copy to finish. Use the token to poll
        for progress and the result or to request cancellation. See
        https://turbopuffer.com/docs/api-overview#asynchronous-requests.

        Args:
          source_namespace: The namespace to copy documents from.

          dest_encryption: (Optional) The encryption configuration for the destination namespace.

          source_api_key: (Optional) An API key for the organization containing the source namespace. Omit
              to copy from the same organization.

          source_region: (Optional) The region of the source namespace, e.g. `aws-us-east-1`. Omit to
              copy from the same region.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return await self._post(
            path_template("/v2/namespaces/{namespace}/async?stainless_overload=startCopyFrom", namespace=namespace),
            body=await async_maybe_transform(
                {
                    "source_namespace": source_namespace,
                    "dest_encryption": dest_encryption,
                    "source_api_key": source_api_key,
                    "source_region": source_region,
                },
                namespace_start_copy_from_params.NamespaceStartCopyFromParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceStartCopyFromResponse,
        )

    async def update_metadata(
        self,
        *,
        namespace: str | None = None,
        pinning: Optional[namespace_update_metadata_params.Pinning] | Omit = omit,
        read_only: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceMetadata:
        """Update metadata configuration for a namespace.

        See
        https://turbopuffer.com/docs/metadata#change-metadata.

        Args:
          pinning: Configuration for namespace pinning.

              - Missing field: no change to pinning configuration
              - `null` or `false`: explicitly remove pinning
              - `true`: enable pinning with default configuration
              - Object: set pinning configuration

          read_only: Set to `true` to reject document and schema writes, or `false` to allow them.
              Writes already in progress may still commit. Metadata updates remain available.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return await self._patch(
            path_template("/v1/namespaces/{namespace}/metadata", namespace=namespace),
            body=await async_maybe_transform(
                {
                    "pinning": pinning,
                    "read_only": read_only,
                },
                namespace_update_metadata_params.NamespaceUpdateMetadataParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceMetadata,
        )

    async def update_schema(
        self,
        *,
        namespace: str | None = None,
        schema: Dict[str, AttributeSchemaParam] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceUpdateSchemaResponse:
        """Update namespace schema.

        See
        https://turbopuffer.com/docs/schema#change-the-schema.

        Args:
          schema: The desired schema for the namespace.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return await self._post(
            path_template("/v1/namespaces/{namespace}/schema", namespace=namespace),
            body=await async_maybe_transform(schema, namespace_update_schema_params.NamespaceUpdateSchemaParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceUpdateSchemaResponse,
        )

    async def write(
        self,
        *,
        namespace: str | None = None,
        branch_from_namespace: BranchFromNamespaceParams | Omit = omit,
        copy_from_namespace: CopyFromNamespaceParams | Omit = omit,
        create_namespace: bool | Omit = omit,
        delete_by_filter: object | Omit = omit,
        delete_by_filter_allow_partial: bool | Omit = omit,
        delete_condition: object | Omit = omit,
        deletes: SequenceNotStr[IDParam] | Omit = omit,
        disable_backpressure: bool | Omit = omit,
        distance_metric: DistanceMetric | Omit = omit,
        encryption: EncryptionParam | Omit = omit,
        patch_by_filter: namespace_write_params.PatchByFilter | Omit = omit,
        patch_by_filter_allow_partial: bool | Omit = omit,
        patch_columns: ColumnsParam | Omit = omit,
        patch_condition: object | Omit = omit,
        patch_rows: Iterable[RowParam] | Omit = omit,
        return_affected_ids: bool | Omit = omit,
        schema: Dict[str, AttributeSchemaParam] | Omit = omit,
        sharding: ShardingConfigParam | Omit = omit,
        upsert_columns: ColumnsParam | Omit = omit,
        upsert_condition: object | Omit = omit,
        upsert_rows: Iterable[RowParam] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx2.Timeout | None | NotGiven = not_given,
    ) -> NamespaceWriteResponse:
        """Create, update, or delete documents.

        See https://turbopuffer.com/docs/write.

        Args:
          branch_from_namespace: Creates an instant, copy-on-write clone of another namespace. The destination
              namespace must be empty. After branching, writes to either namespace don't
              affect the other.

          copy_from_namespace: Copies all documents from another namespace into this one. The destination
              namespace must be empty. Either the name of a namespace in the same organization
              and region, or a configuration object to copy from another organization or
              region.

          create_namespace: If `true`, ensures the namespace is created, even if the request writes no
              documents. Creating an empty namespace requires the `id` type to be declared in
              `schema`. If `false`, a namespace is never created, and a 404 is returned if it
              does not exist. If omitted, a namespace is created by the first request that
              writes documents.

          delete_by_filter: Deletes every document that matches this filter. Uses the same syntax as
              `filters` in a query. Applied before any other write operations in the same
              request. `delete_condition` doesn't apply to it.

          delete_by_filter_allow_partial: If `true`, a `delete_by_filter` that matches more than the maximum number of
              documents (see https://turbopuffer.com/docs/limits) deletes up to that maximum,
              and sets `rows_remaining` in the response if more documents may match. Repeat
              the request to delete the rest. If `false`, such a request fails and deletes
              nothing.

          delete_condition: A condition evaluated against the current value of each document targeted by a
              delete write. Only documents that pass the condition are deleted.

          deletes: The IDs of documents to delete.

          disable_backpressure: Disables write throttling (HTTP 429 responses) when a namespace's unindexed data
              exceeds its limit, such as during initial data loading or bulk updates. While
              over the limit, strongly consistent queries fail, so use eventual consistency
              instead, which searches only part of the unindexed data.

          distance_metric: A function used to calculate vector similarity.

          encryption: The encryption configuration for a namespace.

          patch_by_filter: Sets the attributes in `patch` on every document that matches `filters`. Applied
              after `delete_by_filter` but before any other write operations in the same
              request.

          patch_by_filter_allow_partial: If `true`, a `patch_by_filter` that matches more than the maximum number of
              documents (see https://turbopuffer.com/docs/limits) patches up to that maximum,
              and sets `rows_remaining` in the response if more documents may match. Repeat
              the request to patch the rest. If `false`, such a request fails and patches
              nothing.

          patch_columns: Documents to patch, in a columnar format. Like `upsert_columns`, but only the
              specified attributes are written. Patches to IDs that don't exist are ignored.
              Vector attributes and embedding sources can't be patched.

          patch_condition: A condition evaluated against the current value of each document targeted by a
              patch write. Only documents that pass the condition are patched.

          patch_rows: Documents to patch, in a row-based format. Like `upsert_rows`, but only the
              specified attributes are written. Patches to IDs that don't exist are ignored.
              Vector attributes and embedding sources can't be patched.

          return_affected_ids: If true, return the IDs of affected rows (deleted, patched, upserted) in the
              response. For filtered and conditional writes, only IDs for writes that
              succeeded will be included.

          schema: The schema of the attributes attached to the documents.

          sharding: Configuration for namespace sharding, which partitions a namespace's documents
              across multiple internal shards to scale indexing and query throughput beyond a
              single machine. Sharding can only be configured on a namespace's inaugural
              write, and cannot be added to or changed on an existing namespace.

          upsert_columns: Documents to upsert, in a columnar format. Existing documents with matching IDs
              are overwritten entirely. Use `patch_columns` to update only specific
              attributes.

          upsert_condition: A condition evaluated against the current value of each document targeted by an
              upsert write. Only documents that pass the condition are upserted.

          upsert_rows: Documents to upsert, in a row-based format. Each row has an `id` and any number
              of other attributes. Existing documents with matching IDs are overwritten
              entirely. Use `patch_rows` to update only specific attributes. If the namespace
              has vector attributes, every document must include all of them.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if namespace is None:
            namespace = self._client._get_default_namespace_path_param()
        if not namespace:
            raise ValueError(f"Expected a non-empty value for `namespace` but received {namespace!r}")
        return await self._post(
            path_template("/v2/namespaces/{namespace}", namespace=namespace),
            body=await async_maybe_transform(
                {
                    "branch_from_namespace": branch_from_namespace,
                    "copy_from_namespace": copy_from_namespace,
                    "create_namespace": create_namespace,
                    "delete_by_filter": delete_by_filter,
                    "delete_by_filter_allow_partial": delete_by_filter_allow_partial,
                    "delete_condition": delete_condition,
                    "deletes": deletes,
                    "disable_backpressure": disable_backpressure,
                    "distance_metric": distance_metric,
                    "encryption": encryption,
                    "patch_by_filter": patch_by_filter,
                    "patch_by_filter_allow_partial": patch_by_filter_allow_partial,
                    "patch_columns": patch_columns,
                    "patch_condition": patch_condition,
                    "patch_rows": patch_rows,
                    "return_affected_ids": return_affected_ids,
                    "schema": schema,
                    "sharding": sharding,
                    "upsert_columns": upsert_columns,
                    "upsert_condition": upsert_condition,
                    "upsert_rows": upsert_rows,
                },
                namespace_write_params.NamespaceWriteParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NamespaceWriteResponse,
        )

    async def exists(self) -> bool:
        """Check whether the namespace exists."""
        from .._exceptions import NotFoundError

        try:
            await self.schema()
            return True
        except NotFoundError:
            return False


class NamespacesResourceWithRawResponse:
    def __init__(self, namespaces: NamespacesResource) -> None:
        self._namespaces = namespaces

        self.branch_from = to_raw_response_wrapper(
            namespaces.branch_from,
        )
        self.cancel_copy_from = to_raw_response_wrapper(
            namespaces.cancel_copy_from,
        )
        self.cancel_operation = to_raw_response_wrapper(
            namespaces.cancel_operation,
        )
        self.copy_from = to_raw_response_wrapper(
            namespaces.copy_from,
        )
        self.delete_all = to_raw_response_wrapper(
            namespaces.delete_all,
        )
        self.explain_query = to_raw_response_wrapper(
            namespaces.explain_query,
        )
        self.hint_cache_warm = to_raw_response_wrapper(
            namespaces.hint_cache_warm,
        )
        self.metadata = to_raw_response_wrapper(
            namespaces.metadata,
        )
        self.multi_query = to_raw_response_wrapper(
            namespaces.multi_query,
        )
        self.poll_copy_from = to_raw_response_wrapper(
            namespaces.poll_copy_from,
        )
        self.query = to_raw_response_wrapper(
            namespaces.query,
        )
        self.recall = to_raw_response_wrapper(
            namespaces.recall,
        )
        self.schema = to_raw_response_wrapper(
            namespaces.schema,
        )
        self.start_copy_from = to_raw_response_wrapper(
            namespaces.start_copy_from,
        )
        self.update_metadata = to_raw_response_wrapper(
            namespaces.update_metadata,
        )
        self.update_schema = to_raw_response_wrapper(
            namespaces.update_schema,
        )
        self.write = to_raw_response_wrapper(
            namespaces.write,
        )


class AsyncNamespacesResourceWithRawResponse:
    def __init__(self, namespaces: AsyncNamespacesResource) -> None:
        self._namespaces = namespaces

        self.branch_from = async_to_raw_response_wrapper(
            namespaces.branch_from,
        )
        self.cancel_copy_from = async_to_raw_response_wrapper(
            namespaces.cancel_copy_from,
        )
        self.cancel_operation = async_to_raw_response_wrapper(
            namespaces.cancel_operation,
        )
        self.copy_from = async_to_raw_response_wrapper(
            namespaces.copy_from,
        )
        self.delete_all = async_to_raw_response_wrapper(
            namespaces.delete_all,
        )
        self.explain_query = async_to_raw_response_wrapper(
            namespaces.explain_query,
        )
        self.hint_cache_warm = async_to_raw_response_wrapper(
            namespaces.hint_cache_warm,
        )
        self.metadata = async_to_raw_response_wrapper(
            namespaces.metadata,
        )
        self.multi_query = async_to_raw_response_wrapper(
            namespaces.multi_query,
        )
        self.poll_copy_from = async_to_raw_response_wrapper(
            namespaces.poll_copy_from,
        )
        self.query = async_to_raw_response_wrapper(
            namespaces.query,
        )
        self.recall = async_to_raw_response_wrapper(
            namespaces.recall,
        )
        self.schema = async_to_raw_response_wrapper(
            namespaces.schema,
        )
        self.start_copy_from = async_to_raw_response_wrapper(
            namespaces.start_copy_from,
        )
        self.update_metadata = async_to_raw_response_wrapper(
            namespaces.update_metadata,
        )
        self.update_schema = async_to_raw_response_wrapper(
            namespaces.update_schema,
        )
        self.write = async_to_raw_response_wrapper(
            namespaces.write,
        )


class NamespacesResourceWithStreamingResponse:
    def __init__(self, namespaces: NamespacesResource) -> None:
        self._namespaces = namespaces

        self.branch_from = to_streamed_response_wrapper(
            namespaces.branch_from,
        )
        self.cancel_copy_from = to_streamed_response_wrapper(
            namespaces.cancel_copy_from,
        )
        self.cancel_operation = to_streamed_response_wrapper(
            namespaces.cancel_operation,
        )
        self.copy_from = to_streamed_response_wrapper(
            namespaces.copy_from,
        )
        self.delete_all = to_streamed_response_wrapper(
            namespaces.delete_all,
        )
        self.explain_query = to_streamed_response_wrapper(
            namespaces.explain_query,
        )
        self.hint_cache_warm = to_streamed_response_wrapper(
            namespaces.hint_cache_warm,
        )
        self.metadata = to_streamed_response_wrapper(
            namespaces.metadata,
        )
        self.multi_query = to_streamed_response_wrapper(
            namespaces.multi_query,
        )
        self.poll_copy_from = to_streamed_response_wrapper(
            namespaces.poll_copy_from,
        )
        self.query = to_streamed_response_wrapper(
            namespaces.query,
        )
        self.recall = to_streamed_response_wrapper(
            namespaces.recall,
        )
        self.schema = to_streamed_response_wrapper(
            namespaces.schema,
        )
        self.start_copy_from = to_streamed_response_wrapper(
            namespaces.start_copy_from,
        )
        self.update_metadata = to_streamed_response_wrapper(
            namespaces.update_metadata,
        )
        self.update_schema = to_streamed_response_wrapper(
            namespaces.update_schema,
        )
        self.write = to_streamed_response_wrapper(
            namespaces.write,
        )


class AsyncNamespacesResourceWithStreamingResponse:
    def __init__(self, namespaces: AsyncNamespacesResource) -> None:
        self._namespaces = namespaces

        self.branch_from = async_to_streamed_response_wrapper(
            namespaces.branch_from,
        )
        self.cancel_copy_from = async_to_streamed_response_wrapper(
            namespaces.cancel_copy_from,
        )
        self.cancel_operation = async_to_streamed_response_wrapper(
            namespaces.cancel_operation,
        )
        self.copy_from = async_to_streamed_response_wrapper(
            namespaces.copy_from,
        )
        self.delete_all = async_to_streamed_response_wrapper(
            namespaces.delete_all,
        )
        self.explain_query = async_to_streamed_response_wrapper(
            namespaces.explain_query,
        )
        self.hint_cache_warm = async_to_streamed_response_wrapper(
            namespaces.hint_cache_warm,
        )
        self.metadata = async_to_streamed_response_wrapper(
            namespaces.metadata,
        )
        self.multi_query = async_to_streamed_response_wrapper(
            namespaces.multi_query,
        )
        self.poll_copy_from = async_to_streamed_response_wrapper(
            namespaces.poll_copy_from,
        )
        self.query = async_to_streamed_response_wrapper(
            namespaces.query,
        )
        self.recall = async_to_streamed_response_wrapper(
            namespaces.recall,
        )
        self.schema = async_to_streamed_response_wrapper(
            namespaces.schema,
        )
        self.start_copy_from = async_to_streamed_response_wrapper(
            namespaces.start_copy_from,
        )
        self.update_metadata = async_to_streamed_response_wrapper(
            namespaces.update_metadata,
        )
        self.update_schema = async_to_streamed_response_wrapper(
            namespaces.update_schema,
        )
        self.write = async_to_streamed_response_wrapper(
            namespaces.write,
        )
