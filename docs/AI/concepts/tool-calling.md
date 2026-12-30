---
tags:
  - artificial-intelligence
  - tool-calling
  - knowledge-base
---

# Tool calling

Tool calling (also known as function calling) allows an AI model to ask an
application to execute an operation on its behalf. The operation might be a
web search, a database query, a calculation, or an action in an external
system.

The important distinction is that **the model usually does not execute the
tool itself**. The model decides when a tool would help and produces a
structured request. The application running the model validates and executes
that request, then gives the result back to the model.

This makes tool calling a collaboration between the model and the application
that hosts it.

## The main components

| Component | Responsibility |
| --- | --- |
| Model | Understands the request, decides whether a tool is needed, and generates a tool call. |
| Tool definition | Describes a tool's name, purpose, input parameters, and expected input structure. |
| Orchestrator (host application) | Sends tool definitions to the model, receives tool calls, validates and dispatches them, and manages the conversation loop. |
| Tool implementation | Performs the actual operation and returns a result or error. |

The orchestrator is sometimes called the host, runtime, agent loop, or
application. It is the component that connects model output to real-world
capabilities.

## The tool-calling lifecycle

The typical flow looks like this:

```mermaid
sequenceDiagram
    participant U as User
    participant A as Application / orchestrator
    participant M as AI model
    participant T as Tool

    U->>A: Ask a question
    A->>M: Conversation + available tool definitions
    M-->>A: Tool call (name + structured arguments)
    Note over A: Validate arguments and check permissions
    A->>T: Execute tool
    T-->>A: Tool result (or error)
    A->>M: Original context + tool result
    M-->>A: Final answer (or another tool call)
    A-->>U: Answer
```

In more detail:

1. **The application defines available tools.** Each tool has a name, a
   description, and a parameter schema. The description helps the model
   decide when the tool is appropriate. The schema describes the arguments
   the application expects.
2. **The application sends the request and tool definitions to the model.**
   The model can answer directly or request one or more tool calls, depending
   on the API and configuration.
3. **The model returns a structured tool call.** A call typically contains a
   tool name and arguments represented as structured data, often JSON. It is
   not necessarily ordinary prose that the application should parse.
4. **The application validates and dispatches the call.** It checks that the
   tool exists, that the arguments conform to the expected schema, and that
   the caller is allowed to perform the operation.
5. **The tool executes outside the model.** It may call an API, query a
   database, run application code, or interact with another service.
6. **The application returns the tool result to the model.** The result is
   associated with the relevant tool call so the model can interpret it in
   context.
7. **The model continues.** It may produce a user-facing answer, request
   another tool, or—in some systems—make several calls before answering.

The application controls this loop. It decides which tools are available,
which calls are permitted, how they are executed, and when the interaction
should stop.

## A simple example

Imagine an assistant that can look up the weather. The application registers
a tool with a description and an input schema:

```json
{
  "name": "get_weather",
  "description": "Get the current weather for a location.",
  "parameters": {
    "type": "object",
    "properties": {
      "location": {
        "type": "string",
        "description": "City and country, for example Brussels, Belgium."
      }
    },
    "required": ["location"],
    "additionalProperties": false
  }
}
```

For the question, "What's the weather in Brussels?", the model might return
a tool call equivalent to:

```json
{
  "name": "get_weather",
  "arguments": {
    "location": "Brussels, Belgium"
  }
}
```

The application—not the model—then calls the weather service. Suppose the
service returns:

```json
{
  "temperature_c": 8,
  "conditions": "Cloudy"
}
```

The application sends this result back to the model. The model can then turn
it into a natural-language response, for example: "It's currently 8°C and
cloudy in Brussels."

The model does not need to know how the weather service works. It only needs
to know what the tool does and what input it accepts.

## Tool calls are not the same as tool execution

This distinction is fundamental:

- **Tool selection** is a model decision: which capability would help?
- **Tool-call generation** is the model producing a structured request.
- **Tool execution** is application code performing the requested operation.
- **Result interpretation** is the model using the returned data to continue.

An application should never assume that a tool call is safe just because the
model generated it. Model output is input to the application and must be
treated accordingly.

## Multiple tools and multiple calls

An application can expose many tools at once, such as `search_documents`,
`read_file`, and `send_email`. The model chooses among the tools based on
their descriptions and the user's request.

A task may require a sequence of calls. For example:

1. Search for a document.
2. Read the matching document.
3. Extract the relevant information.
4. Draft an email based on that information.

Some model APIs can return multiple tool calls in one response. The
orchestrator must support the API's calling semantics: it may execute
independent calls in parallel, or execute calls sequentially when later calls
depend on earlier results. It then returns the corresponding results to the
model.

The model may also request another tool after seeing a result. Consequently,
the orchestrator normally runs a loop with limits on the number of
iterations, execution time, and resource consumption.

## Where MCP fits in

The Model Context Protocol (MCP) is a standard protocol for connecting AI
applications to external tools and context providers.

MCP does not replace the model's tool-calling capability. It standardizes
how an application can discover and communicate with tool-providing servers:

- An **MCP host** is the AI application the user interacts with.
- An **MCP client** is the component in the host that maintains a connection
  to an MCP server.
- An **MCP server** exposes capabilities such as tools, resources, and
  prompts.

The host can discover tools from an MCP server and make those tools
available to the model. When the model requests one, the host routes the
request through the MCP client to the server. The server executes the
operation and returns the result through the same path.

In other words, tool calling describes the model/application interaction;
MCP describes one standardized way for the application to connect to
external capabilities.

## Security and reliability

Tool calling gives a model access to capabilities that may have side effects.
The orchestrator therefore remains responsible for security and operational
controls.

Good practices include:

- **Validate every argument.** Check types, required fields, ranges, and
  application-specific constraints. Do not rely solely on the model or its
  schema-constrained output.
- **Enforce authorization outside the model.** A model's decision to call a
  tool is not proof that the user is allowed to use it.
- **Require confirmation for sensitive actions.** Sending messages, making
  purchases, deleting data, or changing permissions may require explicit
  user approval.
- **Use least privilege.** Give each tool only the access it needs. Avoid
  exposing broad credentials or unrestricted system access.
- **Treat tool output as untrusted input.** External content can contain
  incorrect information or prompt-injection attempts. It must not override
  the application's policies or authorization checks.
- **Handle failures explicitly.** Tools can time out, return invalid data, or
  fail. Return a clear, bounded error result rather than silently pretending
