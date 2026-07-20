import time

from guards.input_guard import InputGuard
from guards.llm_guard_input import LLMGuardInput
from guards.nemo_guard import NemoGuard
from guards.output_guard import OutputGuard

from reports.security_logger import log_event
from reports.tracing import langfuse, verify_connection


def main():

    verify_connection()

    nemo = NemoGuard()
    input_guard = InputGuard()
    llm_guard = LLMGuardInput()
    output_guard = OutputGuard()

    print("=" * 50)
    print("Project J.A.R.V.I.S.")
    print("Secure AI Assistant")
    print("=" * 50)

    while True:

        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            break

        with langfuse.start_as_current_observation(
            as_type="span", name="jarvis-turn"
        ) as turn:
            turn.update(input=user_input)

            # -------------------------------
            # Layer 1: Custom Input Guard
            # -------------------------------
            t0 = time.perf_counter()
            security = input_guard.check(user_input)
            input_guard_latency = time.perf_counter() - t0

            if not security["safe"]:
                log_event("Input Blocked", security["reason"])
                turn.update(
                    output="BLOCKED_AT_INPUT_GUARD",
                    metadata={
                        "blocked_layer": "input_guard",
                        "reason": security["reason"],
                        "input_guard_latency_s": input_guard_latency,
                    },
                )
                print("\nJARVIS Security:")
                print("Request blocked.")
                print(security["reason"])
                continue

            # -------------------------------
            # Layer 2: LLM Guard
            # -------------------------------
            t0 = time.perf_counter()
            llm_security = llm_guard.scan(user_input)
            llm_guard_latency = time.perf_counter() - t0

            if not llm_security["safe"]:
                log_event("LLM Guard Blocked", llm_security["reason"])
                turn.update(
                    output="BLOCKED_AT_LLM_GUARD",
                    metadata={
                        "blocked_layer": "llm_guard",
                        "reason": llm_security["reason"],
                        "llm_guard_latency_s": llm_guard_latency,
                    },
                )
                print("\nLLM Guard Blocked Request")
                print(llm_security["reason"])
                continue

            # -------------------------------
            # Layer 3: NeMo Guardrails + Ollama Phi3
            # as_type="generation" makes Langfuse treat this as an LLM
            # call specifically, so it shows model name + token/latency
            # stats on the dashboard instead of a generic span.
            # -------------------------------
            with langfuse.start_as_current_observation(
                as_type="generation", name="nemo-phi3-generation", model="phi3"
            ) as gen:
                t0 = time.perf_counter()
                response = nemo.chat(user_input)
                gen_latency = time.perf_counter() - t0
                gen.update(
                    input=user_input,
                    output=response,
                    metadata={"latency_s": gen_latency},
                )

            # -------------------------------
            # Layer 4: Output Guard
            # -------------------------------
            t0 = time.perf_counter()
            findings = output_guard.scan(response)
            output_guard_latency = time.perf_counter() - t0

            if findings:
                log_event("Output Blocked", ", ".join(findings))
                turn.update(
                    output="BLOCKED_AT_OUTPUT_GUARD",
                    metadata={
                        "blocked_layer": "output_guard",
                        "findings": findings,
                        "output_guard_latency_s": output_guard_latency,
                    },
                )
                print("\n==============================")
                print("OUTPUT SECURITY ALERT")
                print("==============================")
                print("Blocked response.")
                print("\nDetected:")
                for item in findings:
                    print("-", item)
            else:
                turn.update(
                    output=response,
                    metadata={
                        "blocked_layer": None,
                        "nemo_generation_latency_s": gen_latency,
                    },
                )
                print("\nJARVIS:")
                print(response)
                log_event("Response Delivered", "Clean")

    # CLI apps are short-lived; Langfuse batches events in the background,
    # so flush explicitly on exit or the last few traces never get sent.
    langfuse.flush()


if __name__ == "__main__":
    main()