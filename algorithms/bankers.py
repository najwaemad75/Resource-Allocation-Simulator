from dataclasses import dataclass
from typing import List


@dataclass
class ValidationResult:
    is_valid: bool
    message: str


class BankersAlgorithm:
    """تنفيذ خوارزمية المصرفي لـ Deadlock City."""

    @staticmethod
    def _is_non_negative_int_matrix(matrix: List[List[int]]) -> bool:
        if not isinstance(matrix, list) or len(matrix) == 0:
            return False
        cols = len(matrix[0])
        if cols == 0:
            return False
        for row in matrix:
            if not isinstance(row, list) or len(row) != cols:
                return False
            for val in row:
                if isinstance(val, bool) or not isinstance(val, int) or val < 0:
                    return False
        return True

    @staticmethod
    def _is_non_negative_int_vector(vector: List[int], expected_len: int) -> bool:
        if not isinstance(vector, list) or len(vector) != expected_len:
            return False
        for val in vector:
            if isinstance(val, bool) or not isinstance(val, int) or val < 0:
                return False
        return True

    def validate_state(
        self,
        total_resources: List[int],
        allocation: List[List[int]],
        max_need: List[List[int]],
    ) -> ValidationResult:
        if not self._is_non_negative_int_matrix(allocation):
            return ValidationResult(False, "مصفوفة Allocation غير صالحة أو تحتوي قيماً سالبة/غير صحيحة.")

        num_processes = len(allocation)
        num_resources = len(allocation[0])

        if not self._is_non_negative_int_vector(total_resources, num_resources):
            return ValidationResult(False, "متجه total_resources لا يطابق عدد الموارد أو يحتوي قيماً غير صحيحة.")

        if not self._is_non_negative_int_matrix(max_need):
            return ValidationResult(False, "مصفوفة max_need غير صالحة أو تحتوي قيماً غير صحيحة.")

        if len(max_need) != num_processes or len(max_need[0]) != num_resources:
            return ValidationResult(False, "أبعاد max_need لا تطابق أبعاد allocation.")

        allocated_sum = [0] * num_resources
        for i in range(num_processes):
            for j in range(num_resources):
                if allocation[i][j] > max_need[i][j]:
                    return ValidationResult(False, f"العملية P{i} لديها Allocation أكبر من Max في المورد R{j}.")
                allocated_sum[j] += allocation[i][j]

        for j in range(num_resources):
            if allocated_sum[j] > total_resources[j]:
                return ValidationResult(False, f"إجمالي المخصص للمورد R{j} يتجاوز total_resources.")

        return ValidationResult(True, "حالة النظام صالحة.")

    def calculate_need(
        self, allocation: List[List[int]], max_need: List[List[int]]
    ) -> List[List[int]]:
        return [
            [max_need[i][j] - allocation[i][j] for j in range(len(allocation[0]))]
            for i in range(len(allocation))
        ]

    def calculate_available(
        self, total_resources: List[int], allocation: List[List[int]]
    ) -> List[int]:
        num_resources = len(total_resources)
        totals_alloc = [0] * num_resources
        for row in allocation:
            for j in range(num_resources):
                totals_alloc[j] += row[j]
        return [total_resources[j] - totals_alloc[j] for j in range(num_resources)]


    def find_safe_sequence(
        self,
        total_resources: List[int],
        allocation: List[List[int]],
        max_need: List[List[int]],
    ) -> List[int] | None:
        validation = self.validate_state(total_resources, allocation, max_need)
        if not validation.is_valid:
            return None

        num_processes = len(allocation)
        work = self.calculate_available(total_resources, allocation)
        need = self.calculate_need(allocation, max_need)
        finish = [False] * num_processes
        safe_sequence: List[int] = []

        while len(safe_sequence) < num_processes:
            progressed = False
            for i in range(num_processes):
                if not finish[i] and all(need[i][j] <= work[j] for j in range(len(work))):
                    for j in range(len(work)):
                        work[j] += allocation[i][j]
                    finish[i] = True
                    safe_sequence.append(i)
                    progressed = True
            if not progressed:
                return None

        return safe_sequence

    def check_safety(
        self,
        total_resources: List[int],
        allocation: List[List[int]],
        max_need: List[List[int]],
    ) -> tuple[bool, List[int] | None]:
        seq = self.find_safe_sequence(total_resources, allocation, max_need)
        return (seq is not None, seq)

    def check_request(
        self,
        total_resources: List[int],
        allocation: List[List[int]],
        max_need: List[List[int]],
        process_id: int,
        request: List[int],
    ) -> tuple[bool, str, List[int] | None]:
        validation = self.validate_state(total_resources, allocation, max_need)
        if not validation.is_valid:
            return (False, validation.message, None)

        num_processes = len(allocation)
        num_resources = len(total_resources)

        if isinstance(process_id, bool) or not isinstance(process_id, int) or not (0 <= process_id < num_processes):
            return (False, "رقم العملية process_id غير صالح.", None)

        if not self._is_non_negative_int_vector(request, num_resources):
            return (False, "متجه الطلب request غير صالح أو يحتوي قيماً سالبة.", None)

        need = self.calculate_need(allocation, max_need)
        available = self.calculate_available(total_resources, allocation)

        for j in range(num_resources):
            if request[j] > need[process_id][j]:
                return (False, f"الطلب يتجاوز Need المتبقي للعملية P{process_id}.", None)

        for j in range(num_resources):
            if request[j] > available[j]:
                return (False, "الطلب يتجاوز الموارد المتاحة Available حالياً.", None)

        # تجربة التخصيص مؤقتاً
        new_allocation = [row[:] for row in allocation]
        for j in range(num_resources):
            new_allocation[process_id][j] += request[j]

        is_safe, safe_seq = self.check_safety(total_resources, new_allocation, max_need)
        if not is_safe:
            return (False, "رفض الطلب: تخصيصه يؤدي إلى حالة غير آمنة (Unsafe State).", None)

        return (True, "تمت الموافقة على الطلب والحالة تبقى آمنة.", safe_seq)