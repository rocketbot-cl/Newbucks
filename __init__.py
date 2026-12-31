# coding: utf-8
"""
Base para desarrollo de modulos externos.
Para obtener el modulo/Funcion que se esta llamando:
     GetParams("module")

Para obtener las variables enviadas desde formulario/comando Rocketbot:
    var = GetParams(variable)
    Las "variable" se define en forms del archivo package.json

Para modificar la variable de Rocketbot:
    SetVar(Variable_Rocketbot, "dato")

Para obtener una variable de Rocketbot:
    var = GetVar(Variable_Rocketbot)

Para obtener la Opcion seleccionada:
    opcion = GetParams("option")


Para instalar librerias se debe ingresar por terminal a la carpeta "libs"

    pip install <package> -t .

"""
import os
import sys
import traceback

GetParams = GetParams  # type: ignore
SetVar = SetVar  # type: ignore
PrintException = PrintException  # type: ignore


base_path = tmp_global_obj["basepath"]  # type: ignore
cur_path = os.path.join(base_path, "modules", "Newbucks", "libs")

if cur_path not in sys.path:
    sys.path.append(cur_path)

from newbucksClient import NewbucksClient, DEFAULT_CONNECT_TIMEOUT, DEFAULT_READ_TIMEOUT, GET_READ_TIMEOUT  # type: ignore

global mod_newbucks

module = GetParams("module")

try:
    if not mod_newbucks:  # type: ignore
        mod_newbucks = None
except NameError:
    mod_newbucks = None


def to_seconds(timeout_value, default):
    timeout = default
    if timeout_value not in (None, ""):
        try:
            timeout = float(timeout_value)
        except ValueError:
            raise Exception("The timeout must be a number in seconds")
        if timeout <= 0:
            raise Exception("The timeout must be greater than 0")
    return timeout

def as_bool(boolean):
    if isinstance(boolean, str):
        return boolean.strip().lower() in ["true", "1", "yes"]
    else:
        return bool(boolean)

try:
    if module == "connectToNewbucks":
        api_key = GetParams("api_key") or GetParams("apiKey")
        user_id = GetParams("user_id") or GetParams("userId")
        result = GetParams("result")
        connect_timeout = GetParams("connect_timeout")
        read_timeout = GetParams("read_timeout")

        try:
            if not user_id:
                raise Exception("userId is required")

            if not api_key:
                raise Exception("apiKey is required")

            timeout = (to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT), to_seconds(read_timeout, GET_READ_TIMEOUT))
            client = NewbucksClient(api_key=api_key, user_id=user_id, timeout=timeout)
            mod_newbucks = client
            SetVar(result, True)
        except Exception as e:
            PrintException()
            SetVar(result, False)
            raise e

    if module != "connectToNewbucks" and mod_newbucks is None:
        result = GetParams("result")
        if result:
            SetVar(result, False)
            
        raise Exception("Please connect to Newbucks before using this module")

    if module == "listInvoices":
        tenant_id = GetParams("tenant_id")
        search = GetParams("search")
        year = GetParams("year")
        provider = GetParams("provider")
        invoice_type = GetParams("type")
        is_sent = GetParams("is_sent")
        limit = GetParams("limit")
        offset = GetParams("offset")
        result = GetParams("result")
        connect_timeout = GetParams("connect_timeout")
        get_read_timeout = GetParams("get_read_timeout")

        try:
            if not tenant_id:
                raise Exception("Tenant ID is required")

            timeout = (to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT), to_seconds(get_read_timeout, GET_READ_TIMEOUT))

            data = mod_newbucks.list_invoices(
                tenant_id=tenant_id,
                search=search,
                year=year,
                provider=provider,
                invoice_type=invoice_type,
                is_sent=is_sent,
                limit=limit,
                offset=offset,
                timeout=timeout,
            )
            SetVar(result, data)
        except Exception as e:
            PrintException()
            SetVar(result, False)
            raise e

    if module == "listSuppliers":
        tenant_id = GetParams("tenant_id")
        result = GetParams("result")
        connect_timeout = GetParams("connect_timeout")
        get_read_timeout = GetParams("get_read_timeout")

        try:
            if not tenant_id:
                raise Exception("Tenant ID is required")

            timeout = (to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT), to_seconds(get_read_timeout, GET_READ_TIMEOUT))

            data = mod_newbucks.list_suppliers(tenant_id=tenant_id, timeout=timeout)
            SetVar(result, data)
        except Exception as e:
            PrintException()
            SetVar(result, False)
            raise e

    if module == "uploadInvoice":
        tenant_id = GetParams("tenant_id")
        file_path = GetParams("file_path")
        result = GetParams("result")
        connect_timeout = GetParams("connect_timeout")
        read_timeout = GetParams("read_timeout")

        try:
            if not tenant_id:
                raise Exception("Tenant ID is required")

            timeout = (to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT), to_seconds(read_timeout, DEFAULT_READ_TIMEOUT))
            
            if not file_path or not os.path.isfile(file_path):
                raise Exception("Invalid file path")
            
            data = mod_newbucks.upload_invoice(
                tenant_id=tenant_id,
                file_path=file_path,
                timeout=timeout,
            )
            SetVar(result, data)
        except Exception as e:
            PrintException()
            SetVar(result, False)
            raise e

    if module == "getInvoice":
        tenant_id = GetParams("tenant_id")
        invoice_id = GetParams("invoice_id")
        result = GetParams("result")
        connect_timeout = GetParams("connect_timeout")
        get_read_timeout = GetParams("get_read_timeout")

        try:
            if not tenant_id:
                raise Exception("Tenant ID is required")

            if not invoice_id:
                raise Exception("Invoice ID is required")

            timeout = (to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT), to_seconds(get_read_timeout, GET_READ_TIMEOUT))

            data = mod_newbucks.get_invoice(
                tenant_id=tenant_id,
                invoice_id=invoice_id,
                timeout=timeout,
            )
            SetVar(result, data)
        except Exception as e:
            PrintException()
            SetVar(result, False)
            raise e

    if module == "listPayableInvoices":
        tenant_id = GetParams("tenant_id")
        include_paid = as_bool(GetParams("include_paid"))
        result = GetParams("result")
        connect_timeout = GetParams("connect_timeout")
        get_read_timeout = GetParams("get_read_timeout")

        try:
            if not tenant_id:
                raise Exception("Tenant ID is required")

            timeout = (to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT), to_seconds(get_read_timeout, GET_READ_TIMEOUT))

            data = mod_newbucks.list_payable_invoices(
                tenant_id=tenant_id,
                include_paid=include_paid,
                timeout=timeout,
            )
            SetVar(result, data)
        except Exception as e:
            PrintException()
            SetVar(result, False)
            raise e

    if module == "markInvoicePaid":
        tenant_id = GetParams("tenant_id")
        invoice_id = GetParams("invoice_id")
        amount = GetParams("amount")
        payment_date = GetParams("payment_date") or ""
        payment_method = GetParams("payment_method") or ""
        result = GetParams("result")
        connect_timeout = GetParams("connect_timeout")
        read_timeout = GetParams("read_timeout")

        try:
            if not tenant_id:
                raise Exception("Tenant ID is required")

            if not invoice_id:
                raise Exception("Invoice ID is required")

            if amount is None or str(amount).strip() == "":
                raise Exception("Amount is required")

            try:
                amount_num = float(amount)
            except (ValueError, TypeError):
                raise Exception("Amount must be a positive number")
            if amount_num <= 0:
                raise Exception("Amount must be a positive number")

            timeout = (to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT), to_seconds(read_timeout, DEFAULT_READ_TIMEOUT))

            data = mod_newbucks.mark_invoice_paid(
                tenant_id=tenant_id,
                invoice_id=invoice_id,
                amount=amount_num,
                payment_date=payment_date.strip(),
                payment_method=payment_method.strip(),
                timeout=timeout,
            )
            SetVar(result, data)
        except Exception as e:
            PrintException()
            SetVar(result, False)
            raise e

    if module == "getSummary":
        tenant_id = GetParams("tenant_id")
        periodo = GetParams("periodo")
        fecha_evaluacion = GetParams("fecha_evaluacion")
        fecha_comparacion = GetParams("fecha_comparacion")
        result = GetParams("result")
        connect_timeout = GetParams("connect_timeout")
        get_read_timeout = GetParams("get_read_timeout")

        try:
            if not tenant_id:
                raise Exception("Tenant ID is required")

            timeout = (to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT), to_seconds(get_read_timeout, GET_READ_TIMEOUT))

            data = mod_newbucks.get_summary(
                tenant_id=tenant_id,
                periodo=periodo,
                fecha_evaluacion=fecha_evaluacion,
                fecha_comparacion=fecha_comparacion,
                timeout=timeout,
            )
            SetVar(result, data)
        except Exception as e:
            PrintException()
            SetVar(result, False)
            raise e

    if module == "getIntegrationStatus":
        tenant_id = GetParams("tenant_id")
        erp = GetParams("erp")
        result = GetParams("result")
        connect_timeout = GetParams("connect_timeout")
        get_read_timeout = GetParams("get_read_timeout")

        try:
            if not tenant_id:
                raise Exception("Tenant ID is required")

            timeout = (to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT), to_seconds(get_read_timeout, GET_READ_TIMEOUT))

            erp = (erp or "").strip().lower()
            if not erp:
                raise Exception("ERP is required")

            data = mod_newbucks.get_integration_status(
                tenant_id=tenant_id,
                erp=erp,
                timeout=timeout,
            )
            SetVar(result, data)
        except Exception as e:
            PrintException()
            SetVar(result, False)
            raise e

    if module == "customRequest":
        method = GetParams("method") or "GET"
        route = GetParams("route")
        tenant_id = GetParams("tenant_id")
        query = GetParams("query")
        body = GetParams("body")
        result = GetParams("result")
        connect_timeout = GetParams("connect_timeout")
        read_timeout = GetParams("read_timeout")

        try:

            if method == "GET":
                timeout = (to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT), to_seconds(read_timeout, GET_READ_TIMEOUT))
            else:
                timeout = (to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT), to_seconds(read_timeout, DEFAULT_READ_TIMEOUT))

            route = (route or "").strip()
            if not route:
                raise Exception("Route is required")
            if route.lower().startswith(("http://", "https://")):
                raise Exception("Route must be a path of the Newbucks API (e.g. /invoices/stats)")
            if not route.startswith("/"):
                route = f"/{route}"

            data = mod_newbucks.custom_request(
                method=method,
                route=route,
                tenant_id=tenant_id,
                query=query,
                body=body,
                timeout=timeout,
            )
            SetVar(result, data)
        except Exception as e:
            PrintException()
            SetVar(result, False)
            raise e

except Exception as e:
    traceback.print_exc()
    PrintException()
    raise e