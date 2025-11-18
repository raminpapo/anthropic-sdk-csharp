# Documentation: BetaMemoryTool20250818RenameCommand.cs

## File Metadata

| Property | Value |
|----------|-------|
| **Source Path** | `./src/Anthropic/Models/Beta/Messages/BetaMemoryTool20250818RenameCommand.cs` |
| **File Name** | `BetaMemoryTool20250818RenameCommand.cs` |
| **Extension** | `.cs` |
| **Size** | 4449 bytes |
| **Lines** | 139 |
| **Characters** | 4311 |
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

[JsonConverter(typeof(ModelConverter<BetaMemoryTool20250818RenameCommand>))]
public sealed record class BetaMemoryTool20250818RenameCommand
    : ModelBase,
        IFromRaw<BetaMemoryTool20250818RenameCommand>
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
    /// New path for the file or directory
    /// </summary>
    public required string NewPath
    {
        get
        {
            if (!this._properties.TryGetValue("new_path", out JsonElement element))
                throw new AnthropicInvalidDataException(
                    "'new_path' cannot be null",
                    new ArgumentOutOfRangeException("new_path", "Missing required argument")
                );

            return JsonSerializer.Deserialize<string>(element, ModelBase.SerializerOptions)
                ?? throw new AnthropicInvalidDataException(
                    "'new_path' cannot be null",
                    new ArgumentNullException("new_path")
                );
        }
        init
        {
            this._properties["new_path"] = JsonSerializer.SerializeToElement(
                value,
                ModelBase.SerializerOptions
            );
        }
    }

    /// <summary>
    /// Current path of the file or directory
    /// </summary>
    public required string OldPath
    {
        get
        {
            if (!this._properties.TryGetValue("old_path", out JsonElement element))
                throw new AnthropicInvalidDataException(
                    "'old_path' cannot be null",
                    new ArgumentOutOfRangeException("old_path", "Missing required argument")
                );

            return JsonSerializer.Deserialize<string>(element, ModelBase.SerializerOptions)
                ?? throw new AnthropicInvalidDataException(
                    "'old_path' cannot be null",
                    new ArgumentNullException("old_path")
                );
        }
        init
        {
            this._properties["old_path"] = JsonSerializer.SerializeToElement(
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
                JsonSerializer.Deserialize<JsonElement>("\"rename\"")
            )
        )
        {
            throw new AnthropicInvalidDataException("Invalid value given for constant");
        }
        _ = this.NewPath;
        _ = this.OldPath;
    }

    public BetaMemoryTool20250818RenameCommand()
    {
        this.Command = JsonSerializer.Deserialize<JsonElement>("\"rename\"");
    }

    public BetaMemoryTool20250818RenameCommand(IReadOnlyDictionary<string, JsonElement> properties)
    {
        this._properties = [.. properties];

        this.Command = JsonSerializer.Deserialize<JsonElement>("\"rename\"");
    }

#pragma warning disable CS8618
    [SetsRequiredMembers]
    BetaMemoryTool20250818RenameCommand(FrozenDictionary<string, JsonElement> properties)
    {
        this._properties = [.. properties];
    }
#pragma warning restore CS8618

    public static BetaMemoryTool20250818RenameCommand FromRawUnchecked(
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

**Classes:** BetaMemoryTool20250818RenameCommand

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

Corresponding test file may be located at: `./src/Anthropic.Tests/Models/Beta/Messages/BetaMemoryTool20250818RenameCommandTest.cs`


---

*Documentation generated by World's Best Repo Book Generator v1.0.0*
