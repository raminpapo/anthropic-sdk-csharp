# Documentation: MessageService.cs

## File Metadata

| Property | Value |
|----------|-------|
| **Source Path** | `./src/Anthropic/Services/Beta/MessageService.cs` |
| **File Name** | `MessageService.cs` |
| **Extension** | `.cs` |
| **Size** | 4247 bytes |
| **Lines** | 131 |
| **Characters** | 4117 |
| **Truncated** | No |

---

## Original Source Code

```csharp
using System;
using System.Collections.Generic;
using System.Linq;
using System.Net.Http;
using System.Runtime.CompilerServices;
using System.Text.Json;
using System.Threading;
using System.Threading.Tasks;
using Anthropic.Core;
using Anthropic.Models.Beta.Messages;
using Anthropic.Services.Beta.Messages;

namespace Anthropic.Services.Beta;

public sealed class MessageService : global::Anthropic.Services.Beta.IMessageService
{
    public global::Anthropic.Services.Beta.IMessageService WithOptions(
        Func<ClientOptions, ClientOptions> modifier
    )
    {
        return new global::Anthropic.Services.Beta.MessageService(
            this._client.WithOptions(modifier)
        );
    }

    readonly IAnthropicClient _client;

    public MessageService(IAnthropicClient client)
    {
        _client = client;
        _batches = new(() => new BatchService(client));
    }

    readonly Lazy<IBatchService> _batches;
    public IBatchService Batches
    {
        get { return _batches.Value; }
    }

    public async Task<BetaMessage> Create(
        MessageCreateParams parameters,
        CancellationToken cancellationToken = default
    )
    {
        HttpRequest<MessageCreateParams> request = new()
        {
            Method = HttpMethod.Post,
            Params = parameters,
        };
        using var response = await this
            ._client.WithOptions(options =>
                options with
                {
                    Timeout = options.Timeout ?? TimeSpan.FromMinutes(10),
                }
            )
            .Execute(request, cancellationToken)
            .ConfigureAwait(false);
        var betaMessage = await response
            .Deserialize<BetaMessage>(cancellationToken)
            .ConfigureAwait(false);
        if (this._client.ResponseValidation)
        {
            betaMessage.Validate();
        }
        return betaMessage;
    }

    public async IAsyncEnumerable<BetaRawMessageStreamEvent> CreateStreaming(
        MessageCreateParams parameters,
        [EnumeratorCancellation] CancellationToken cancellationToken = default
    )
    {
#if NET5_0_OR_GREATER
        Dictionary<string, JsonElement> bodyProperties = new(parameters.BodyProperties)
        {
            ["stream"] = JsonSerializer.Deserialize<JsonElement>("true"),
        };
#else
        var bodyProperties = parameters.BodyProperties.ToDictionary(e => e.Key, e => e.Value);
        bodyProperties["stream"] = JsonSerializer.Deserialize<JsonElement>("true");
#endif
        HttpRequest<MessageCreateParams> request = new()
        {
            Method = HttpMethod.Post,
            Params = parameters,
        };
        using var response = await this
            ._client.WithOptions(options =>
                options with
                {
                    Timeout = options.Timeout ?? TimeSpan.FromMinutes(10),
                }
            )
            .Execute(request, cancellationToken)
            .ConfigureAwait(false);
        await foreach (var message in SseMessage.GetEnumerable(response.Message, cancellationToken))
        {
            var betaMessage = message.Deserialize<BetaRawMessageStreamEvent>();
            if (this._client.ResponseValidation)
            {
                betaMessage.Validate();
            }
            yield return betaMessage;
        }
    }

    public async Task<BetaMessageTokensCount> CountTokens(
        MessageCountTokensParams parameters,
        CancellationToken cancellationToken = default
    )
    {
        HttpRequest<MessageCountTokensParams> request = new()
        {
            Method = HttpMethod.Post,
            Params = parameters,
        };
        using var response = await this
            ._client.Execute(request, cancellationToken)
            .ConfigureAwait(false);
        var betaMessageTokensCount = await response
            .Deserialize<BetaMessageTokensCount>(cancellationToken)
            .ConfigureAwait(false);
        if (this._client.ResponseValidation)
        {
            betaMessageTokensCount.Validate();
        }
        return betaMessageTokensCount;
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

**Namespace(s):** Anthropic.Services.Beta

**Classes:** MessageService

**Public Methods (3):** Create, CreateStreaming, CountTokens


---

## Related Files

Related files will be linked here based on dependencies and imports.

**Dependencies (using statements):**

- `System`
- `System.Collections.Generic`
- `System.Linq`
- `System.Net.Http`
- `System.Runtime.CompilerServices`
- `System.Text.Json`
- `System.Threading`
- `System.Threading.Tasks`
- `Anthropic.Core`
- `Anthropic.Models.Beta.Messages`
- ... and 1 more


---

## Usage and Examples

**Public API Methods:**

- `Create()`
- `CreateStreaming()`
- `CountTokens()`


---

## Security and Performance Notes

No immediate security concerns identified.

**Performance:** Uses asynchronous operations for better performance.


---

## Testing

Corresponding test file may be located at: `./src/Anthropic.Tests/Services/Beta/MessageServiceTest.cs`


---

*Documentation generated by World's Best Repo Book Generator v1.0.0*
