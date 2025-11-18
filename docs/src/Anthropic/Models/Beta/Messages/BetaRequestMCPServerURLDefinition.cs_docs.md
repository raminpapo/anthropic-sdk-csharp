# Documentation: BetaRequestMCPServerURLDefinition.cs

## File Metadata

| Property | Value |
|----------|-------|
| **Source Path** | `./src/Anthropic/Models/Beta/Messages/BetaRequestMCPServerURLDefinition.cs` |
| **File Name** | `BetaRequestMCPServerURLDefinition.cs` |
| **Extension** | `.cs` |
| **Size** | 5259 bytes |
| **Lines** | 166 |
| **Characters** | 5094 |
| **Truncated** | No |

---

## Original Source Code

```csharp
using System;
using System.Collections.Frozen;
using System.Collections.Generic;
using System.Diagnostics.CodeAnalysis;
using System.Text.Json;
using System.Text.Json.Serialization;
using Anthropic.Core;
using Anthropic.Exceptions;

namespace Anthropic.Models.Beta.Messages;

[JsonConverter(typeof(ModelConverter<BetaRequestMCPServerURLDefinition>))]
public sealed record class BetaRequestMCPServerURLDefinition
    : ModelBase,
        IFromRaw<BetaRequestMCPServerURLDefinition>
{
    public required string Name
    {
        get
        {
            if (!this._properties.TryGetValue("name", out JsonElement element))
                throw new AnthropicInvalidDataException(
                    "'name' cannot be null",
                    new ArgumentOutOfRangeException("name", "Missing required argument")
                );

            return JsonSerializer.Deserialize<string>(element, ModelBase.SerializerOptions)
                ?? throw new AnthropicInvalidDataException(
                    "'name' cannot be null",
                    new ArgumentNullException("name")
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
                    new ArgumentOutOfRangeException("type", "Missing required argument")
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

    public required string URL
    {
        get
        {
            if (!this._properties.TryGetValue("url", out JsonElement element))
                throw new AnthropicInvalidDataException(
                    "'url' cannot be null",
                    new ArgumentOutOfRangeException("url", "Missing required argument")
                );

            return JsonSerializer.Deserialize<string>(element, ModelBase.SerializerOptions)
                ?? throw new AnthropicInvalidDataException(
                    "'url' cannot be null",
                    new ArgumentNullException("url")
                );
        }
        init
        {
            this._properties["url"] = JsonSerializer.SerializeToElement(
                value,
                ModelBase.SerializerOptions
            );
        }
    }

    public string? AuthorizationToken
    {
        get
        {
            if (!this._properties.TryGetValue("authorization_token", out JsonElement element))
                return null;

            return JsonSerializer.Deserialize<string?>(element, ModelBase.SerializerOptions);
        }
        init
        {
            this._properties["authorization_token"] = JsonSerializer.SerializeToElement(
                value,
                ModelBase.SerializerOptions
            );
        }
    }

    public BetaRequestMCPServerToolConfiguration? ToolConfiguration
    {
        get
        {
            if (!this._properties.TryGetValue("tool_configuration", out JsonElement element))
                return null;

            return JsonSerializer.Deserialize<BetaRequestMCPServerToolConfiguration?>(
                element,
                ModelBase.SerializerOptions
            );
        }
        init
        {
            this._properties["tool_configuration"] = JsonSerializer.SerializeToElement(
                value,
                ModelBase.SerializerOptions
            );
        }
    }

    public override void Validate()
    {
        _ = this.Name;
        if (!JsonElement.DeepEquals(this.Type, JsonSerializer.Deserialize<JsonElement>("\"url\"")))
        {
            throw new AnthropicInvalidDataException("Invalid value given for constant");
        }
        _ = this.URL;
        _ = this.AuthorizationToken;
        this.ToolConfiguration?.Validate();
    }

    public BetaRequestMCPServerURLDefinition()
    {
        this.Type = JsonSerializer.Deserialize<JsonElement>("\"url\"");
    }

    public BetaRequestMCPServerURLDefinition(IReadOnlyDictionary<string, JsonElement> properties)
    {
        this._properties = [.. properties];

        this.Type = JsonSerializer.Deserialize<JsonElement>("\"url\"");
    }

#pragma warning disable CS8618
    [SetsRequiredMembers]
    BetaRequestMCPServerURLDefinition(FrozenDictionary<string, JsonElement> properties)
    {
        this._properties = [.. properties];
    }
#pragma warning restore CS8618

    public static BetaRequestMCPServerURLDefinition FromRawUnchecked(
        IReadOnlyDictionary<string, JsonElement> properties
    )
    {
        return new(FrozenDictionary.ToFrozenDictionary(properties));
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

**Classes:** BetaRequestMCPServerURLDefinition

**Public Methods (2):** Validate, FromRawUnchecked


---

## Related Files

Related files will be linked here based on dependencies and imports.

**Dependencies (using statements):**

- `System`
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

Corresponding test file may be located at: `./src/Anthropic.Tests/Models/Beta/Messages/BetaRequestMCPServerURLDefinitionTest.cs`


---

*Documentation generated by World's Best Repo Book Generator v1.0.0*
