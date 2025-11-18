# Documentation: WebSearchToolResultBlockParamContent.cs

## File Metadata

| Property | Value |
|----------|-------|
| **Source Path** | `./src/Anthropic/Models/Messages/WebSearchToolResultBlockParamContent.cs` |
| **File Name** | `WebSearchToolResultBlockParamContent.cs` |
| **Extension** | `.cs` |
| **Size** | 5551 bytes |
| **Lines** | 171 |
| **Characters** | 5381 |
| **Truncated** | No |

---

## Original Source Code

```csharp
using System.Collections.Generic;
using System.Collections.Immutable;
using System.Diagnostics.CodeAnalysis;
using System.Text.Json;
using System.Text.Json.Serialization;
using Anthropic.Exceptions;
using System = System;

namespace Anthropic.Models.Messages;

[JsonConverter(typeof(WebSearchToolResultBlockParamContentConverter))]
public record class WebSearchToolResultBlockParamContent
{
    public object Value { get; private init; }

    public WebSearchToolResultBlockParamContent(IReadOnlyList<WebSearchResultBlockParam> value)
    {
        Value = ImmutableArray.ToImmutableArray(value);
    }

    public WebSearchToolResultBlockParamContent(WebSearchToolRequestError value)
    {
        Value = value;
    }

    WebSearchToolResultBlockParamContent(UnknownVariant value)
    {
        Value = value;
    }

    public static WebSearchToolResultBlockParamContent CreateUnknownVariant(JsonElement value)
    {
        return new(new UnknownVariant(value));
    }

    public bool TryPickItem([NotNullWhen(true)] out IReadOnlyList<WebSearchResultBlockParam>? value)
    {
        value = this.Value as IReadOnlyList<WebSearchResultBlockParam>;
        return value != null;
    }

    public bool TryPickRequestError([NotNullWhen(true)] out WebSearchToolRequestError? value)
    {
        value = this.Value as WebSearchToolRequestError;
        return value != null;
    }

    public void Switch(
        System::Action<IReadOnlyList<WebSearchResultBlockParam>> webSearchToolResultBlockItem,
        System::Action<WebSearchToolRequestError> requestError
    )
    {
        switch (this.Value)
        {
            case List<WebSearchResultBlockParam> value:
                webSearchToolResultBlockItem(value);
                break;
            case WebSearchToolRequestError value:
                requestError(value);
                break;
            default:
                throw new AnthropicInvalidDataException(
                    "Data did not match any variant of WebSearchToolResultBlockParamContent"
                );
        }
    }

    public T Match<T>(
        System::Func<IReadOnlyList<WebSearchResultBlockParam>, T> webSearchToolResultBlockItem,
        System::Func<WebSearchToolRequestError, T> requestError
    )
    {
        return this.Value switch
        {
            IReadOnlyList<WebSearchResultBlockParam> value => webSearchToolResultBlockItem(value),
            WebSearchToolRequestError value => requestError(value),
            _ => throw new AnthropicInvalidDataException(
                "Data did not match any variant of WebSearchToolResultBlockParamContent"
            ),
        };
    }

    public static implicit operator WebSearchToolResultBlockParamContent(
        List<WebSearchResultBlockParam> value
    ) => new((IReadOnlyList<WebSearchResultBlockParam>)value);

    public static implicit operator WebSearchToolResultBlockParamContent(
        WebSearchToolRequestError value
    ) => new(value);

    public void Validate()
    {
        if (this.Value is UnknownVariant)
        {
            throw new AnthropicInvalidDataException(
                "Data did not match any variant of WebSearchToolResultBlockParamContent"
            );
        }
    }

    record struct UnknownVariant(JsonElement value);
}

sealed class WebSearchToolResultBlockParamContentConverter
    : JsonConverter<WebSearchToolResultBlockParamContent>
{
    public override WebSearchToolResultBlockParamContent? Read(
        ref Utf8JsonReader reader,
        System::Type typeToConvert,
        JsonSerializerOptions options
    )
    {
        List<AnthropicInvalidDataException> exceptions = [];

        try
        {
            var deserialized = JsonSerializer.Deserialize<WebSearchToolRequestError>(
                ref reader,
                options
            );
            if (deserialized != null)
            {
                deserialized.Validate();
                return new WebSearchToolResultBlockParamContent(deserialized);
            }
        }
        catch (System::Exception e) when (e is JsonException || e is AnthropicInvalidDataException)
        {
            exceptions.Add(
                new AnthropicInvalidDataException(
                    "Data does not match union variant 'WebSearchToolRequestError'",
                    e
                )
            );
        }

        try
        {
            var deserialized = JsonSerializer.Deserialize<List<WebSearchResultBlockParam>>(
                ref reader,
                options
            );
            if (deserialized != null)
            {
                return new WebSearchToolResultBlockParamContent(deserialized);
            }
        }
        catch (System::Exception e) when (e is JsonException || e is AnthropicInvalidDataException)
        {
            exceptions.Add(
                new AnthropicInvalidDataException(
                    "Data does not match union variant 'List<WebSearchResultBlockParam>'",
                    e
                )
            );
        }

        throw new System::AggregateException(exceptions);
    }

    public override void Write(
        Utf8JsonWriter writer,
        WebSearchToolResultBlockParamContent value,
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

**Namespace(s):** Anthropic.Models.Messages

**Classes:** WebSearchToolResultBlockParamContent, WebSearchToolResultBlockParamContentConverter

**Public Methods (6):** CreateUnknownVariant, TryPickItem, TryPickRequestError, Switch, Validate, Write


---

## Related Files

Related files will be linked here based on dependencies and imports.

**Dependencies (using statements):**

- `System.Collections.Generic`
- `System.Collections.Immutable`
- `System.Diagnostics.CodeAnalysis`
- `System.Text.Json`
- `System.Text.Json.Serialization`
- `Anthropic.Exceptions`


---

## Usage and Examples

**Public API Methods:**

- `CreateUnknownVariant()`
- `TryPickItem()`
- `TryPickRequestError()`
- `Switch()`
- `Validate()`


---

## Security and Performance Notes

No immediate security concerns identified.


---

## Testing

Corresponding test file may be located at: `./src/Anthropic.Tests/Models/Messages/WebSearchToolResultBlockParamContentTest.cs`


---

*Documentation generated by World's Best Repo Book Generator v1.0.0*
