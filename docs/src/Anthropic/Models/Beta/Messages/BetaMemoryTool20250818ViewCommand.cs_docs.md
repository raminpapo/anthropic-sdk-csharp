# Documentation: BetaMemoryTool20250818ViewCommand.cs

## File Metadata

| Property | Value |
|----------|-------|
| **Source Path** | `./src/Anthropic/Models/Beta/Messages/BetaMemoryTool20250818ViewCommand.cs` |
| **File Name** | `BetaMemoryTool20250818ViewCommand.cs` |
| **Extension** | `.cs` |
| **Size** | 4271 bytes |
| **Lines** | 144 |
| **Characters** | 4128 |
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

[JsonConverter(typeof(ModelConverter<BetaMemoryTool20250818ViewCommand>))]
public sealed record class BetaMemoryTool20250818ViewCommand
    : ModelBase,
        IFromRaw<BetaMemoryTool20250818ViewCommand>
{
    /// <summary>
    /// Command type identifier
    /// </summary>
    public JsonElement Command
    {
        get
        {
            if (!this._properties.TryGetValue("command", out JsonElement element))
                throw new AnthropicInvalidDataException(
                    "'command' cannot be null",
                    new ArgumentOutOfRangeException("command", "Missing required argument")
                );

            return JsonSerializer.Deserialize<JsonElement>(element, ModelBase.SerializerOptions);
        }
        init
        {
            this._properties["command"] = JsonSerializer.SerializeToElement(
                value,
                ModelBase.SerializerOptions
            );
        }
    }

    /// <summary>
    /// Path to directory or file to view
    /// </summary>
    public required string Path
    {
        get
        {
            if (!this._properties.TryGetValue("path", out JsonElement element))
                throw new AnthropicInvalidDataException(
                    "'path' cannot be null",
                    new ArgumentOutOfRangeException("path", "Missing required argument")
                );

            return JsonSerializer.Deserialize<string>(element, ModelBase.SerializerOptions)
                ?? throw new AnthropicInvalidDataException(
                    "'path' cannot be null",
                    new ArgumentNullException("path")
                );
        }
        init
        {
            this._properties["path"] = JsonSerializer.SerializeToElement(
                value,
                ModelBase.SerializerOptions
            );
        }
    }

    /// <summary>
    /// Optional line range for viewing specific lines
    /// </summary>
    public List<long>? ViewRange
    {
        get
        {
            if (!this._properties.TryGetValue("view_range", out JsonElement element))
                return null;

            return JsonSerializer.Deserialize<List<long>?>(element, ModelBase.SerializerOptions);
        }
        init
        {
            if (value == null)
            {
                return;
            }

            this._properties["view_range"] = JsonSerializer.SerializeToElement(
                value,
                ModelBase.SerializerOptions
            );
        }
    }

    public override void Validate()
    {
        if (
            !JsonElement.DeepEquals(
                this.Command,
                JsonSerializer.Deserialize<JsonElement>("\"view\"")
            )
        )
        {
            throw new AnthropicInvalidDataException("Invalid value given for constant");
        }
        _ = this.Path;
        _ = this.ViewRange;
    }

    public BetaMemoryTool20250818ViewCommand()
    {
        this.Command = JsonSerializer.Deserialize<JsonElement>("\"view\"");
    }

    public BetaMemoryTool20250818ViewCommand(IReadOnlyDictionary<string, JsonElement> properties)
    {
        this._properties = [.. properties];

        this.Command = JsonSerializer.Deserialize<JsonElement>("\"view\"");
    }

#pragma warning disable CS8618
    [SetsRequiredMembers]
    BetaMemoryTool20250818ViewCommand(FrozenDictionary<string, JsonElement> properties)
    {
        this._properties = [.. properties];
    }
#pragma warning restore CS8618

    public static BetaMemoryTool20250818ViewCommand FromRawUnchecked(
        IReadOnlyDictionary<string, JsonElement> properties
    )
    {
        return new(FrozenDictionary.ToFrozenDictionary(properties));
    }

    [SetsRequiredMembers]
    public BetaMemoryTool20250818ViewCommand(string path)
        : this()
    {
        this.Path = path;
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

**Classes:** BetaMemoryTool20250818ViewCommand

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

Corresponding test file may be located at: `./src/Anthropic.Tests/Models/Beta/Messages/BetaMemoryTool20250818ViewCommandTest.cs`


---

*Documentation generated by World's Best Repo Book Generator v1.0.0*
