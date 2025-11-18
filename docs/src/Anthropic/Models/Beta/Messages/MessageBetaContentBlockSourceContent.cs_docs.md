# Documentation: MessageBetaContentBlockSourceContent.cs

## File Metadata

| Property | Value |
|----------|-------|
| **Source Path** | `./src/Anthropic/Models/Beta/Messages/MessageBetaContentBlockSourceContent.cs` |
| **File Name** | `MessageBetaContentBlockSourceContent.cs` |
| **Extension** | `.cs` |
| **Size** | 6784 bytes |
| **Lines** | 218 |
| **Characters** | 6567 |
| **Truncated** | No |

---

## Original Source Code

```csharp
using System.Collections.Generic;
using System.Diagnostics.CodeAnalysis;
using System.Text.Json;
using System.Text.Json.Serialization;
using Anthropic.Exceptions;
using System = System;

namespace Anthropic.Models.Beta.Messages;

[JsonConverter(typeof(MessageBetaContentBlockSourceContentConverter))]
public record class MessageBetaContentBlockSourceContent
{
    public object Value { get; private init; }

    public JsonElement Type
    {
        get { return Match(textBlockParam: (x) => x.Type, imageBlockParam: (x) => x.Type); }
    }

    public BetaCacheControlEphemeral? CacheControl
    {
        get
        {
            return Match<BetaCacheControlEphemeral?>(
                textBlockParam: (x) => x.CacheControl,
                imageBlockParam: (x) => x.CacheControl
            );
        }
    }

    public MessageBetaContentBlockSourceContent(BetaTextBlockParam value)
    {
        Value = value;
    }

    public MessageBetaContentBlockSourceContent(BetaImageBlockParam value)
    {
        Value = value;
    }

    MessageBetaContentBlockSourceContent(UnknownVariant value)
    {
        Value = value;
    }

    public static MessageBetaContentBlockSourceContent CreateUnknownVariant(JsonElement value)
    {
        return new(new UnknownVariant(value));
    }

    public bool TryPickTextBlockParam([NotNullWhen(true)] out BetaTextBlockParam? value)
    {
        value = this.Value as BetaTextBlockParam;
        return value != null;
    }

    public bool TryPickImageBlockParam([NotNullWhen(true)] out BetaImageBlockParam? value)
    {
        value = this.Value as BetaImageBlockParam;
        return value != null;
    }

    public void Switch(
        System::Action<BetaTextBlockParam> textBlockParam,
        System::Action<BetaImageBlockParam> imageBlockParam
    )
    {
        switch (this.Value)
        {
            case BetaTextBlockParam value:
                textBlockParam(value);
                break;
            case BetaImageBlockParam value:
                imageBlockParam(value);
                break;
            default:
                throw new AnthropicInvalidDataException(
                    "Data did not match any variant of MessageBetaContentBlockSourceContent"
                );
        }
    }

    public T Match<T>(
        System::Func<BetaTextBlockParam, T> textBlockParam,
        System::Func<BetaImageBlockParam, T> imageBlockParam
    )
    {
        return this.Value switch
        {
            BetaTextBlockParam value => textBlockParam(value),
            BetaImageBlockParam value => imageBlockParam(value),
            _ => throw new AnthropicInvalidDataException(
                "Data did not match any variant of MessageBetaContentBlockSourceContent"
            ),
        };
    }

    public static implicit operator MessageBetaContentBlockSourceContent(
        BetaTextBlockParam value
    ) => new(value);

    public static implicit operator MessageBetaContentBlockSourceContent(
        BetaImageBlockParam value
    ) => new(value);

    public void Validate()
    {
        if (this.Value is UnknownVariant)
        {
            throw new AnthropicInvalidDataException(
                "Data did not match any variant of MessageBetaContentBlockSourceContent"
            );
        }
    }

    record struct UnknownVariant(JsonElement value);
}

sealed class MessageBetaContentBlockSourceContentConverter
    : JsonConverter<MessageBetaContentBlockSourceContent>
{
    public override MessageBetaContentBlockSourceContent? Read(
        ref Utf8JsonReader reader,
        System::Type typeToConvert,
        JsonSerializerOptions options
    )
    {
        var json = JsonSerializer.Deserialize<JsonElement>(ref reader, options);
        string? type;
        try
        {
            type = json.GetProperty("type").GetString();
        }
        catch
        {
            type = null;
        }

        switch (type)
        {
            case "text":
            {
                List<AnthropicInvalidDataException> exceptions = [];

                try
                {
                    var deserialized = JsonSerializer.Deserialize<BetaTextBlockParam>(
                        json,
                        options
                    );
                    if (deserialized != null)
                    {
                        deserialized.Validate();
                        return new MessageBetaContentBlockSourceContent(deserialized);
                    }
                }
                catch (System::Exception e)
                    when (e is JsonException || e is AnthropicInvalidDataException)
                {
                    exceptions.Add(
                        new AnthropicInvalidDataException(
                            "Data does not match union variant 'BetaTextBlockParam'",
                            e
                        )
                    );
                }

                throw new System::AggregateException(exceptions);
            }
            case "image":
            {
                List<AnthropicInvalidDataException> exceptions = [];

                try
                {
                    var deserialized = JsonSerializer.Deserialize<BetaImageBlockParam>(
                        json,
                        options
                    );
                    if (deserialized != null)
                    {
                        deserialized.Validate();
                        return new MessageBetaContentBlockSourceContent(deserialized);
                    }
                }
                catch (System::Exception e)
                    when (e is JsonException || e is AnthropicInvalidDataException)
                {
                    exceptions.Add(
                        new AnthropicInvalidDataException(
                            "Data does not match union variant 'BetaImageBlockParam'",
                            e
                        )
                    );
                }

                throw new System::AggregateException(exceptions);
            }
            default:
            {
                throw new AnthropicInvalidDataException(
                    "Could not find valid union variant to represent data"
                );
            }
        }
    }

    public override void Write(
        Utf8JsonWriter writer,
        MessageBetaContentBlockSourceContent value,
        JsonSerializerOptions options
    )
    {
        object variant = value.Value;
        JsonSerializer.Serialize(writer, variant, options);
    }
}

```

---

## High-Level Overview

This C# file defines classes that are part of the Anthropic SDK.

Defines exception or error handling logic.

---

## Detailed Analysis

### C# File Structure

**Namespace(s):** Anthropic.Models.Beta.Messages

**Classes:** MessageBetaContentBlockSourceContent, MessageBetaContentBlockSourceContentConverter

**Public Methods (6):** CreateUnknownVariant, TryPickTextBlockParam, TryPickImageBlockParam, Switch, Validate, Write


---

## Related Files

Related files will be linked here based on dependencies and imports.

**Dependencies (using statements):**

- `System.Collections.Generic`
- `System.Diagnostics.CodeAnalysis`
- `System.Text.Json`
- `System.Text.Json.Serialization`
- `Anthropic.Exceptions`


---

## Usage and Examples

**Public API Methods:**

- `CreateUnknownVariant()`
- `TryPickTextBlockParam()`
- `TryPickImageBlockParam()`
- `Switch()`
- `Validate()`


---

## Security and Performance Notes

No immediate security concerns identified.


---

## Testing

Corresponding test file may be located at: `./src/Anthropic.Tests/Models/Beta/Messages/MessageBetaContentBlockSourceContentTest.cs`


---

*Documentation generated by World's Best Repo Book Generator v1.0.0*
