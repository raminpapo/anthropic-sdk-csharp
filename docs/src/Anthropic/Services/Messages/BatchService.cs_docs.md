# Documentation: BatchService.cs

## File Metadata

| Property | Value |
|----------|-------|
| **Source Path** | `./src/Anthropic/Services/Messages/BatchService.cs` |
| **File Name** | `BatchService.cs` |
| **Extension** | `.cs` |
| **Size** | 5292 bytes |
| **Lines** | 168 |
| **Characters** | 5125 |
| **Truncated** | No |

---

## Original Source Code

```csharp
using System;
using System.Collections.Generic;
using System.Net.Http;
using System.Runtime.CompilerServices;
using System.Threading;
using System.Threading.Tasks;
using Anthropic.Core;
using Anthropic.Models.Messages.Batches;

namespace Anthropic.Services.Messages;

public sealed class BatchService : IBatchService
{
    public IBatchService WithOptions(Func<ClientOptions, ClientOptions> modifier)
    {
        return new BatchService(this._client.WithOptions(modifier));
    }

    readonly IAnthropicClient _client;

    public BatchService(IAnthropicClient client)
    {
        _client = client;
    }

    public async Task<MessageBatch> Create(
        BatchCreateParams parameters,
        CancellationToken cancellationToken = default
    )
    {
        HttpRequest<BatchCreateParams> request = new()
        {
            Method = HttpMethod.Post,
            Params = parameters,
        };
        using var response = await this
            ._client.Execute(request, cancellationToken)
            .ConfigureAwait(false);
        var messageBatch = await response
            .Deserialize<MessageBatch>(cancellationToken)
            .ConfigureAwait(false);
        if (this._client.ResponseValidation)
        {
            messageBatch.Validate();
        }
        return messageBatch;
    }

    public async Task<MessageBatch> Retrieve(
        BatchRetrieveParams parameters,
        CancellationToken cancellationToken = default
    )
    {
        HttpRequest<BatchRetrieveParams> request = new()
        {
            Method = HttpMethod.Get,
            Params = parameters,
        };
        using var response = await this
            ._client.Execute(request, cancellationToken)
            .ConfigureAwait(false);
        var messageBatch = await response
            .Deserialize<MessageBatch>(cancellationToken)
            .ConfigureAwait(false);
        if (this._client.ResponseValidation)
        {
            messageBatch.Validate();
        }
        return messageBatch;
    }

    public async Task<BatchListPageResponse> List(
        BatchListParams? parameters = null,
        CancellationToken cancellationToken = default
    )
    {
        parameters ??= new();

        HttpRequest<BatchListParams> request = new()
        {
            Method = HttpMethod.Get,
            Params = parameters,
        };
        using var response = await this
            ._client.Execute(request, cancellationToken)
            .ConfigureAwait(false);
        var page = await response
            .Deserialize<BatchListPageResponse>(cancellationToken)
            .ConfigureAwait(false);
        if (this._client.ResponseValidation)
        {
            page.Validate();
        }
        return page;
    }

    public async Task<DeletedMessageBatch> Delete(
        BatchDeleteParams parameters,
        CancellationToken cancellationToken = default
    )
    {
        HttpRequest<BatchDeleteParams> request = new()
        {
            Method = HttpMethod.Delete,
            Params = parameters,
        };
        using var response = await this
            ._client.Execute(request, cancellationToken)
            .ConfigureAwait(false);
        var deletedMessageBatch = await response
            .Deserialize<DeletedMessageBatch>(cancellationToken)
            .ConfigureAwait(false);
        if (this._client.ResponseValidation)
        {
            deletedMessageBatch.Validate();
        }
        return deletedMessageBatch;
    }

    public async Task<MessageBatch> Cancel(
        BatchCancelParams parameters,
        CancellationToken cancellationToken = default
    )
    {
        HttpRequest<BatchCancelParams> request = new()
        {
            Method = HttpMethod.Post,
            Params = parameters,
        };
        using var response = await this
            ._client.Execute(request, cancellationToken)
            .ConfigureAwait(false);
        var messageBatch = await response
            .Deserialize<MessageBatch>(cancellationToken)
            .ConfigureAwait(false);
        if (this._client.ResponseValidation)
        {
            messageBatch.Validate();
        }
        return messageBatch;
    }

    public async IAsyncEnumerable<MessageBatchIndividualResponse> ResultsStreaming(
        BatchResultsParams parameters,
        [EnumeratorCancellation] CancellationToken cancellationToken = default
    )
    {
        HttpRequest<BatchResultsParams> request = new()
        {
            Method = HttpMethod.Get,
            Params = parameters,
        };
        using var response = await this
            ._client.Execute(request, cancellationToken)
            .ConfigureAwait(false);
        await foreach (var message in SseMessage.GetEnumerable(response.Message, cancellationToken))
        {
            var messageBatchIndividualResponse =
                message.Deserialize<MessageBatchIndividualResponse>();
            if (this._client.ResponseValidation)
            {
                messageBatchIndividualResponse.Validate();
            }
            yield return messageBatchIndividualResponse;
        }
    }
}

```

---

## High-Level Overview

This C# file defines classes that are part of the Anthropic SDK.

Contains asynchronous operations.

Implements service layer functionality.

---

## Detailed Analysis

### C# File Structure

**Namespace(s):** Anthropic.Services.Messages

**Classes:** BatchService

**Public Methods (7):** WithOptions, Create, Retrieve, List, Delete, Cancel, ResultsStreaming


---

## Related Files

Related files will be linked here based on dependencies and imports.

**Dependencies (using statements):**

- `System`
- `System.Collections.Generic`
- `System.Net.Http`
- `System.Runtime.CompilerServices`
- `System.Threading`
- `System.Threading.Tasks`
- `Anthropic.Core`
- `Anthropic.Models.Messages.Batches`


---

## Usage and Examples

**Public API Methods:**

- `WithOptions()`
- `Create()`
- `Retrieve()`
- `List()`
- `Delete()`


---

## Security and Performance Notes

No immediate security concerns identified.

**Performance:** Uses asynchronous operations for better performance.


---

## Testing

Corresponding test file may be located at: `./src/Anthropic.Tests/Services/Messages/BatchServiceTest.cs`


---

*Documentation generated by World's Best Repo Book Generator v1.0.0*
