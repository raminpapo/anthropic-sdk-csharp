# Documentation: BetaToolBash20250124.cs

## File Metadata

| Property | Value |
|----------|-------|
| **Source Path** | `./src/Anthropic/Models/Beta/Messages/BetaToolBash20250124.cs` |
| **File Name** | `BetaToolBash20250124.cs` |
| **Extension** | `.cs` |
| **Size** | 4815 bytes |
| **Lines** | 157 |
| **Characters** | 4659 |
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

[JsonConverter(typeof(ModelConverter<BetaToolBash20250124>))]
public sealed record class BetaToolBash20250124 : ModelBase, IFromRaw<BetaToolBash20250124>
{
    /// <summary>
    /// Name of the tool.
    ///
    /// <para>This is how the tool will be called by the model and in `tool_use` blocks.</para>
    /// </summary>
    public JsonElement Name
    {
        get
        {
            if (!this._properties.TryGetValue("name", out JsonElement element))
                throw new AnthropicInvalidDataException(
                    "'name' cannot be null",
                    new ArgumentOutOfRangeException("name", "Missing required argument")
                );

            return JsonSerializer.Deserialize<JsonElement>(element, ModelBase.SerializerOptions);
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

    /// <summary>
    /// Create a cache control breakpoint at this content block.
    /// </summary>
    public BetaCacheControlEphemeral? CacheControl
    {
        get
        {
            if (!this._properties.TryGetValue("cache_control", out JsonElement element))
                return null;

            return JsonSerializer.Deserialize<BetaCacheControlEphemeral?>(
                element,
                ModelBase.SerializerOptions
            );
        }
        init
        {
            this._properties["cache_control"] = JsonSerializer.SerializeToElement(
                value,
                ModelBase.SerializerOptions
            );
        }
    }

    public bool? Strict
    {
        get
        {
            if (!this._properties.TryGetValue("strict", out JsonElement element))
                return null;

            return JsonSerializer.Deserialize<bool?>(element, ModelBase.SerializerOptions);
        }
        init
        {
            if (value == null)
            {
                return;
            }

            this._properties["strict"] = JsonSerializer.SerializeToElement(
                value,
                ModelBase.SerializerOptions
            );
        }
    }

    public override void Validate()
    {
        if (!JsonElement.DeepEquals(this.Name, JsonSerializer.Deserialize<JsonElement>("\"bash\"")))
        {
            throw new AnthropicInvalidDataException("Invalid value given for constant");
        }
        if (
            !JsonElement.DeepEquals(
                this.Type,
                JsonSerializer.Deserialize<JsonElement>("\"bash_20250124\"")
            )
        )
        {
            throw new AnthropicInvalidDataException("Invalid value given for constant");
        }
        this.CacheControl?.Validate();
        _ = this.Strict;
    }

    public BetaToolBash20250124()
    {
        this.Name = JsonSerializer.Deserialize<JsonElement>("\"bash\"");
        this.Type = JsonSerializer.Deserialize<JsonElement>("\"bash_20250124\"");
    }

    public BetaToolBash20250124(IReadOnlyDictionary<string, JsonElement> properties)
    {
        this._properties = [.. properties];

        this.Name = JsonSerializer.Deserialize<JsonElement>("\"bash\"");
        this.Type = JsonSerializer.Deserialize<JsonElement>("\"bash_20250124\"");
    }

#pragma warning disable CS8618
    [SetsRequiredMembers]
    BetaToolBash20250124(FrozenDictionary<string, JsonElement> properties)
    {
        this._properties = [.. properties];
    }
#pragma warning restore CS8618

    public static BetaToolBash20250124 FromRawUnchecked(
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

**Classes:** BetaToolBash20250124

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

Corresponding test file may be located at: `./src/Anthropic.Tests/Models/Beta/Messages/BetaToolBash20250124Test.cs`


---

*Documentation generated by World's Best Repo Book Generator v1.0.0*
