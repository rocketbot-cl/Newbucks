# coding: utf-8
"""
Newbucks API Client
"""

import json
import os
from datetime import datetime, timezone
from urllib.parse import quote

import requests

BASE_URL = "https://newbucks-backend-app-595yy.ondigitalocean.app"
API_KEY_HEADER = "x-api-key"

DEFAULT_CONNECT_TIMEOUT = 30   # seconds to establish the connection
DEFAULT_READ_TIMEOUT = 300     # seconds to wait for POST response
GET_READ_TIMEOUT = 60          # seconds to wait for GET responses

GET_TIMEOUT = (DEFAULT_CONNECT_TIMEOUT, GET_READ_TIMEOUT)
POST_TIMEOUT = (DEFAULT_CONNECT_TIMEOUT, DEFAULT_READ_TIMEOUT)

POST = "POST"
GET = "GET"


def request(method, url, timeout=GET_TIMEOUT, **kwargs):
    try:
        return requests.request(method, url, timeout=timeout, **kwargs)
    except requests.exceptions.ConnectTimeout:
        raise Exception(f"Could not connect to Newbucks within {timeout[0]:g} seconds.")
    except requests.exceptions.ReadTimeout:
        raise Exception(f"Newbucks did not respond within {timeout[1]:g} seconds.")
    except requests.exceptions.ConnectionError as e:
        raise Exception(f"Connection error with Newbucks: {e}")


def _parse_json_param(value, name):
    if value is None or str(value).strip() == "":
        return None

    try:
        return json.loads(value)
    except (ValueError, TypeError):
        raise Exception(f"{name} is not a valid JSON")


def _parse_iso_date(date_str):
    if not date_str:
        return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")

    try:
        #The function does not accept the date ending with Z instead of +00:00.
        date_str = date_str.replace("Z", "+00:00")
        parsed_date = datetime.fromisoformat(date_str)

        if parsed_date.tzinfo is None:
            parsed_date = parsed_date.replace(tzinfo=timezone.utc)

        return parsed_date.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")
    except ValueError:
        raise Exception("Payment date is not valid (use YYYY-MM-DD)")


class NewbucksClient:
    def __init__(self, api_key, user_id=None, timeout=GET_TIMEOUT):
        self.api_key = api_key
        self.user_id = user_id
        self.base_url = BASE_URL
        
        self._validate(user_id=user_id, timeout=timeout)

    def _validate(self, user_id, timeout=GET_TIMEOUT):
        """
        Validates the API KEY using a GET request to /auth/me
        """

        res = request(
            GET,
            f"{self.base_url}/auth/me",
            headers=self._headers(),
            params={"userId": user_id},
            allow_redirects=False,
            timeout=timeout,
        )

        if res.status_code in (401, 403) or (300 <= res.status_code < 400):
            raise Exception("Invalid API Key")

        if not res.ok:
            detail = res.text or ""
            raise Exception(f"Newbucks API error ({res.status_code}): {detail}")

        try:
            body = res.json()
        except ValueError:
            raise Exception("Invalid API Key")

        if not isinstance(body, dict):
            raise Exception("Invalid API Key")

        return body
    
    def _headers(self, extra=None):
        headers = {
            API_KEY_HEADER: self.api_key,
            "Accept": "application/json",
        }
        if extra:
            headers.update(extra)
        return headers

    def _handle_response(self, res,):
        if res.status_code in (401, 403):
            raise Exception("Invalid API Key")

        text = res.text or ""
        if not res.ok:
            raise Exception(f"Newbucks API error ({res.status_code}): {text}")

        if not text:
            return {}

        return res.json()

    def list_invoices(
        self,
        tenant_id,
        search=None,
        year=None,
        provider=None,
        invoice_type=None,
        is_sent=None,
        limit=None,
        offset=None,
        timeout=GET_TIMEOUT,
    ):
        """
        Lists invoices for a tenant using a GET request to /invoices
        """
        
        params = {"tenant_id": tenant_id}
        optional = {
            "search": search,
            "year": year,
            "provider": provider,
            "type": invoice_type,
            "is_sent": is_sent,
            "limit": limit,
            "offset": offset,
        }
        for key, value in optional.items():
            if value not in (None, ""):
                params[key] = str(value)

        res = request(
            GET,
            f"{self.base_url}/invoices",
            headers=self._headers(),
            params=params,
            timeout=timeout,
        )
        return self._handle_response(res)

    def list_suppliers(self, tenant_id, timeout=GET_TIMEOUT):
        """
        Lists suppliers for a tenant
        """

        res = request(
            GET,
            f"{self.base_url}/suppliers",
            headers=self._headers(),
            params={"tenant_id": tenant_id},
            timeout=timeout,
        )
        return self._handle_response(res)

    def upload_invoice(self, tenant_id, file_path, timeout=POST_TIMEOUT):
        """
        Uploads an invoice ZIP file
        """

        file_name = os.path.basename(file_path)
        _, ext = os.path.splitext(file_name)
        ext = ext.lstrip(".").lower()

        if ext != "zip":
            raise Exception("Only ZIP files are supported by Newbucks for now")

        with open(file_path, "rb") as f:
            files = {"file": (file_name, f, "application/zip")}
            res = request(
                POST,
                f"{self.base_url}/ingestion/upload",
                headers=self._headers(),
                params={"tenant_id": tenant_id},
                files=files,
                timeout=timeout,
            )

        try:
            data = self._handle_response(res)
        except ValueError:
            return {"status": "uploaded", "response": res.text}

        return data if res.text else {"status": "uploaded"}


    def get_invoice(self, tenant_id, invoice_id, timeout=GET_TIMEOUT):
        """
        Get a tenant's invoice by ID 
        """

        encoded_id = quote(str(invoice_id), safe="")
        res = request(
            GET,
            f"{self.base_url}/invoices/{encoded_id}",
            headers=self._headers(),
            params={"tenant_id": tenant_id},
            timeout=timeout,
        )
        return self._handle_response(res)

    def list_payable_invoices(self, tenant_id, include_paid=False, timeout=GET_TIMEOUT):
        """
        Lists payable invoices for a tenant
        """
        params = {"tenant_id": tenant_id}
        if include_paid:
            params["include_paid"] = str(include_paid).strip().lower()

        res = request(
            GET,
            f"{self.base_url}/invoices/payable",
            headers=self._headers(),
            params=params,
            timeout=timeout,
        )
        return self._handle_response(res)

    def mark_invoice_paid(
        self,
        tenant_id,
        invoice_id,
        amount,
        payment_date=None,
        payment_method=None,
        timeout=POST_TIMEOUT,
    ):
        """
        Marks an invoice as paid
        """

        payment_date_iso = _parse_iso_date(payment_date)
        method = payment_method if payment_method else "42"

        encoded_id = quote(str(invoice_id), safe="")
        payload = {
            "amount": amount,
            "paymentDate": payment_date_iso,
            "paymentMethod": method,
        }

        res = request(
            POST,
            f"{self.base_url}/invoices/{encoded_id}/pay",
            headers=self._headers({"Content-Type": "application/json"}),
            params={"tenant_id": tenant_id},
            json=payload,
            timeout=timeout,
        )

        try:
            data = self._handle_response(res)
        except ValueError:
            return {"status": "paid", "response": res.text}

        return data if res.text else {"status": "paid"}
    
    def get_summary(
        self,
        tenant_id,
        periodo=None,
        fecha_evaluacion=None,
        fecha_comparacion=None,
        timeout=GET_TIMEOUT,
    ):
        """
        Returns summary and invoice statistics
        """
        raw_summary_params = {
            "tenant_id": tenant_id,
            "periodo": periodo,
            "fecha_evaluacion": fecha_evaluacion,
            "fecha_comparacion": fecha_comparacion,
        }
        summary_params = {}
        for key, value in raw_summary_params.items():
            if value and value.strip() != "":
                summary_params[key] = value

        summary_res = request(
            GET,
            f"{self.base_url}/analytics/summary",
            headers=self._headers(),
            params=summary_params,
            timeout=timeout,
        )
        summary = self._handle_response(summary_res)

        stats_res = request(
            GET,
            f"{self.base_url}/invoices/stats",
            headers=self._headers(),
            params={"tenant_id": tenant_id},
            timeout=timeout,
        )
        stats = self._handle_response(stats_res)

        return {"summary": summary, "invoiceStats": stats}

    def get_integration_status(self, tenant_id, erp, timeout=GET_TIMEOUT):
        """
        Returns the ERP integration status
        """

        res = request(
            GET,
            f"{self.base_url}/integrations/{erp}/status",
            headers=self._headers(),
            params={"tenantId": tenant_id},
            timeout=timeout,
        )
        return self._handle_response(res)

    def custom_request(
        self,
        method,
        route,
        tenant_id=None,
        query=None,
        body=None,
        timeout=None,
    ):
        """
        Sends a custom HTTP request to the specified Newbucks API endpoint
        """

        if timeout is None:
            timeout = GET_TIMEOUT if method == GET else POST_TIMEOUT

        query_dict = _parse_json_param(query, "Query") or {}
        if not isinstance(query_dict, dict):
            raise Exception("Query must be a JSON object")

        body_data = _parse_json_param(body, "Body")

        if tenant_id and "tenant_id" not in query_dict:
            query_dict["tenant_id"] = tenant_id.strip()

        params = {}
        for k, v in query_dict.items():
            if v is not None and str(v) != "":
                params[k] = str(v)

        kwargs = {
            "headers": self._headers(),
            "params": params or None,
            "timeout": timeout,
        }
        if body_data is not None and method != GET:
            kwargs["headers"]["Content-Type"] = "application/json"
            kwargs["json"] = body_data

        res = request(method, f"{self.base_url}{route}", **kwargs)

        try:
            data = self._handle_response(res)
        except ValueError:
            return {"status": f"{res.status_code}", "response": res.text}

        return data if res.text else {"status": f"{res.status_code}"}