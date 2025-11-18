# Documentation: BetaServerToolUseBlock.cs

## File Metadata

| Property | Value |
|----------|-------|
| **Source Path** | `./src/Anthropic/Models/Beta/Messages/BetaServerToolUseBlock.cs` |
| **File Name** | `BetaServerToolUseBlock.cs` |
| **Extension** | `.cs` |
| **Size** | 6519 bytes |
| **Lines** | 205 |
| **Characters** | 6315 |
| **Truncated** | No |

---

## Original Source Code

```csharp
using System.Collections.Frozen;
using System.Collections.Generic;
using System.Diagnostics.CodeAnalysis;
using System.Text.Json;
using System.Text.Json.Serialization;
using Anthropic.Core;
using Anthropic.Exceptions;
using System = System;

namespace Anthropic.Models.Beta.Messages;

[JsonConverter(typeof(ModelConverter<BetaServerToolUseBlock>))]
public sealed record class BetaServerToolUseBlock : ModelBase, IFromRaw<BetaServerToolUseBlock>
{
    public required string ID
    {
        get
        {
            if (!this._properties.TryGetValue("id", out JsonElement element))
                throw new AnthropicInvalidDataException(
                    "'id' cannot be null",
                    new System::ArgumentOutOfRangeException("id", "Missing required argument")
                );

            return JsonSerializer.Deserialize<string>(element, ModelBase.SerializerOptions)
                ?? throw new AnthropicInvalidDataException(
                    "'id' cannot be null",
                    new System::ArgumentNullException("id")
                );
        }
        init
        {
            this._properties["id"] = JsonSerializer.SerializeToElement(
                value,
                ModelBase.SerializerOptions
            );
        }
    }

    public required Dictionary<string, JsonElement> Input
    {
        get
        {
            if (!this._properties.TryGetValue("input", out JsonElement element))
                throw new AnthropicInvalidDataException(
                    "'input' cannot be null",
                    new System::ArgumentOutOfRangeException("input", "Missing required argument")
                );

            return JsonSerializer.Deserialize<Dictionary<string, JsonElement>>(
                    element,
                    ModelBase.SerializerOptions
                )
                ?? throw new AnthropicInvalidDataException(
                    "'input' cannot be null",
                    new System::ArgumentNullException("input")
                );
        }
        init
        {
            this._properties["input"] = JsonSerializer.SerializeToElement(
                value,
                ModelBase.SerializerOptions
            );
        }
    }

    public required ApiEnum<string, Name> Name
    {
        get
        {
            if (!this._properties.TryGetValue("name", out JsonElement element))
                throw new AnthropicInvalidDataException(
                    "'name' cannot be null",
                    new System::ArgumentOutOfRangeException("name", "Missing required argument")
                );

            return JsonSerializer.Deserialize<ApiEnum<string, Name>>(
                element,
                ModelBase.SerializerOptions
            );
        }
        init
        {
            this._properties["name"] = JsonSerializer.SerializeToElement(
                value,
                ModelBase.SerializerOptions
            );
        }
    }

    public JsonElement Type
    {
        get
        {
            if (!this._properties.TryGetValue("type", out JsonElement element))
                throw new AnthropicInvalidDataException(
                    "'type' cannot be null",
                    new System::ArgumentOutOfRangeException("type", "Missing required argument")
                );

            return JsonSerializer.Deserialize<JsonElement>(element, ModelBase.SerializerOptions);
        }
        init
        {
            this._properties["type"] = JsonSerializer.SerializeToElement(
                value,
                ModelBase.SerializerOptions
            );
        }
    }

    public override void Validate()
    {
        _ = this.ID;
        _ = this.Input;
        this.Name.Validate();
        if (
            !JsonElement.DeepEquals(
                this.Type,
                JsonSerializer.Deserialize<JsonElement>("\"server_tool_use\"")
            )
        )
        {
            throw new AnthropicInvalidDataException("Invalid value given for constant");
        }
    }

    public BetaServerToolUseBlock()
    {
        this.Type = JsonSerializer.Deserialize<JsonElement>("\"server_tool_use\"");
    }

    public BetaServerToolUseBlock(IReadOnlyDictionary<string, JsonElement> properties)
    {
        this._properties = [.. properties];

        this.Type = JsonSerializer.Deserialize<JsonElement>("\"server_tool_use\"");
    }

#pragma warning disable CS8618
    [SetsRequiredMembers]
    BetaServerToolUseBlock(FrozenDictionary<string, JsonElement> properties)
    {
        this._properties = [.. properties];
    }
#pragma warning restore CS8618

    public static BetaServerToolUseBlock FromRawUnchecked(
        IReadOnlyDictionary<string, JsonElement> properties
    )
    {
        return new(FrozenDictionary.ToFrozenDictionary(properties));
    }
}

[JsonConverter(typeof(NameConverter))]
public enum Name
{
    WebSearch,
    WebFetch,
    CodeExecution,
    BashCodeExecution,
    TextEditorCodeExecution,
}

sealed class NameConverter : JsonConverter<Name>
{
    public override Name Read(
        ref Utf8JsonReader reader,
        System::Type typeToConvert,
        JsonSerializerOptions options
    )
    {
        return JsonSerializer.Deserialize<string>(ref reader, options) switch
        {
            "web_search" => Name.WebSearch,
            "web_fetch" => Name.WebFetch,
            "code_execution" => Name.CodeExecution,
            "bash_code_execution" => Name.BashCodeExecution,
            "text_editor_code_execution" => Name.TextEditorCodeExecution,
            _ => (Name)(-1),
        };
    }

    public override void Write(Utf8JsonWriter writer, Name value, JsonSerializerOptions options)
    {
        JsonSerializer.Serialize(
            writer,
            value switch
            {
                Name.WebSearch => "web_search",
                Name.WebFetch => "web_fetch",
                Name.CodeExecution => "code_execution",
                Name.BashCodeExecution => "bash_code_execution",
                Name.TextEditorCodeExecution => "text_editor_code_execution",
                _ => throw new AnthropicInvalidDataException(
                    string.Format("Invalid value '{0}' in {1}", value, nameof(value))
                ),
            },
            options
        );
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

**Classes:** BetaServerToolUseBlock, NameConverter

**Enums:** Name

**Public Methods (4):** Validate, FromRawUnchecked, Read, Write


---

## Related Files

Related files will be linked here based on dependencies and imports.

**Dependencies (using statements):**

- `System.Collections.Frozen`
- `System.Collections.Generic`
- `System.Diagnostics.CodeAnalysis`
- `System.Text.Json`
- `System.Text.Json.Serialization`
- `Anthropic.Core`
- `Anthropic.Exceptions`


---

## Usage and Examples

**Public API Methods:**

- `FromRawUnchecked()`


---

## Security and Performance Notes

No immediate security concerns identified.


---

## Testing

Corresponding test file may be located at: `./src/Anthropic.Tests/Models/Beta/Messages/BetaServerToolUseBlockTest.cs`


---

*Documentation generated by World's Best Repo Book Generator v1.0.0*
