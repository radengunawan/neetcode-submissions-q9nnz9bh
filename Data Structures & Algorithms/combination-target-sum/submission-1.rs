impl Solution {
    pub fn combination_sum(nums: Vec<i32>, target: i32) -> Vec<Vec<i32>> {
        let mut res = Vec::new();

        fn dfs(nums: &[i32], target: i32, i: usize, cur: &mut Vec<i32>, total: i32, res: &mut Vec<Vec<i32>>) {
            if total == target {
                res.push(cur.clone());
                return;
            }
            if i >= nums.len() || total > target {
                return;
            }
            cur.push(nums[i]);
            dfs(nums, target, i, cur, total + nums[i], res);
            cur.pop();
            dfs(nums, target, i + 1, cur, total, res);
        }

        dfs(&nums, target, 0, &mut vec![], 0, &mut res);
        res
    }
}