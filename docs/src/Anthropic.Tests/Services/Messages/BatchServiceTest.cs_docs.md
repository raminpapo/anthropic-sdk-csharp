# Documentation: BatchServiceTest.cs

## File Metadata

| Property | Value |
|----------|-------|
| **Source Path** | `./src/Anthropic.Tests/Services/Messages/BatchServiceTest.cs` |
| **File Name** | `BatchServiceTest.cs` |
| **Extension** | `.cs` |
| **Size** | 5965 bytes |
| **Lines** | 148 |
| **Characters** | 5818 |
| **Truncated** | No |

---

## Original Source Code

```csharp
using System.Collections.Generic;
using System.Text.Json;
using System.Threading.Tasks;
using Anthropic.Tests;
using Anthropic.Models.Messages.Batches;
using Messages = Anthropic.Models.Messages;

namespace Anthropic.Tests.Services.Messages;

public class BatchServiceTest
{
    [Theory]
    [AnthropicTestClients]    
    [AnthropicTestData(TestSupportTypes.Anthropic, "Claude3_7SonnetLatest")]
    [AnthropicTestData(TestSupportTypes.Foundry, "claude-sonnet-45-2")]
    public async Task Create_Works(IAnthropicClient client, string modelName)
    {
        var messageBatch = await client.Messages.Batches.Create(
            new()
            {
                Requests =
                [
                    new()
                    {
                        CustomID = "my-custom-id-1",
                        Params = new()
                        {
                            MaxTokens = 1024,
                            Messages =
                            [
                                new() { Content = "Hello, world", Role = Models.Messages.Role.User },
                            ],
                            Model = modelName,
                            Metadata = new() { UserID = "13803d75-b4b5-4c3e-b2a2-6f21399b021b" },
                            ServiceTier = ServiceTier.Auto,
                            StopSequences = ["string"],
                            Stream = true,
                            System = new(
                                [
                                    new Models.Messages.TextBlockParam()
                                    {
                                        Text = "Today's date is 2024-06-01.",
                                        CacheControl = new() { TTL = Messages::TTL.TTL5m },
                                        Citations =
                                        [
                                            new Messages::CitationCharLocationParam()
                                            {
                                                CitedText = "cited_text",
                                                DocumentIndex = 0,
                                                DocumentTitle = "x",
                                                EndCharIndex = 0,
                                                StartCharIndex = 0,
                                            },
                                        ],
                                    },
                                ]
                            ),
                            Temperature = 1,
                            Thinking = new Messages::ThinkingConfigEnabled(1024),
                            ToolChoice = new Messages::ToolChoiceAuto()
                            {
                                DisableParallelToolUse = true,
                            },
                            Tools =
                            [
                                new Messages::Tool()
                                {
                                    InputSchema = new()
                                    {
                                        Properties1 = new Dictionary<string, JsonElement>()
                                        {
                                            {
                                                "location",
                                                JsonSerializer.SerializeToElement("bar")
                                            },
                                            { "unit", JsonSerializer.SerializeToElement("bar") },
                                        },
                                        Required = ["location"],
                                    },
                                    Name = "name",
                                    CacheControl = new() { TTL = Messages::TTL.TTL5m },
                                    Description = "Get the current weather in a given location",
                                    Type = Messages::Type.Custom,
                                },
                            ],
                            TopK = 5,
                            TopP = 0.7,
                        },
                    },
                ],
            }
        );
        messageBatch.Validate();
    }

    [Theory]
    [AnthropicTestClients]
    public async Task Retrieve_Works(IAnthropicClient client)
    {
        var messageBatch = await client.Messages.Batches.Retrieve(
            new() { MessageBatchID = "message_batch_id" }
        );
        messageBatch.Validate();
    }

    [Theory]
    [AnthropicTestClients]
    public async Task List_Works(IAnthropicClient client)
    {
        var page = await client.Messages.Batches.List();
        page.Validate();
    }

    [Theory]
    [AnthropicTestClients]
    public async Task Delete_Works(IAnthropicClient client)
    {
        var deletedMessageBatch = await client.Messages.Batches.Delete(
            new() { MessageBatchID = "message_batch_id" }
        );
        deletedMessageBatch.Validate();
    }

    [Theory]
    [AnthropicTestClients]
    public async Task Cancel_Works(IAnthropicClient client)
    {
        var messageBatch = await client.Messages.Batches.Cancel(
            new() { MessageBatchID = "message_batch_id" }
        );
        messageBatch.Validate();
    }

    [Theory(Skip = "Prism doesn't support application/x-jsonl responses")]
    [AnthropicTestClients]
    public async Task ResultsStreaming_Works(IAnthropicClient client)
    {
        var stream = client.Messages.Batches.ResultsStreaming(
            new() { MessageBatchID = "message_batch_id" }
        );

        await foreach (var messageBatchIndividualResponse in stream)
        {
            messageBatchIndividualResponse.Validate();
        }
    }
}

```

---

## High-Level Overview

This C# file defines classes that are part of the Anthropic SDK.

Contains asynchronous operations.

This is a test file containing unit tests.

Implements service layer functionality.

---

## Detailed Analysis

### C# File Structure

**Namespace(s):** Anthropic.Tests.Services.Messages

**Classes:** BatchServiceTest

**Public Methods (6):** Create_Works, Retrieve_Works, List_Works, Delete_Works, Cancel_Works, ResultsStreaming_Works


---

## Related Files

Related files will be linked here based on dependencies and imports.

**Dependencies (using statements):**

- `System.Collections.Generic`
- `System.Text.Json`
- `System.Threading.Tasks`
- `Anthropic.Tests`
- `Anthropic.Models.Messages.Batches`


---

## Usage and Examples

**Public API Methods:**

- `Create_Works()`
- `Retrieve_Works()`
- `List_Works()`
- `Delete_Works()`
- `Cancel_Works()`


---

## Security and Performance Notes

No immediate security concerns identified.

**Performance:** Uses asynchronous operations for better performance.


---

## Testing

This is a test file. Run tests with `dotnet test`.


---

*Documentation generated by World's Best Repo Book Generator v1.0.0*
